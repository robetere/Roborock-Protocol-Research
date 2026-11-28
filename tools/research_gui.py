"""Roborock Research desktop plugin downloader and offline analysis extractor."""
import asyncio, logging, queue, threading
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from plugin_acquisition import Account,download,extract_bundle,verify_existing_plugin,next_copy_path

class Worker:
    def __init__(self):
        self.loop=asyncio.new_event_loop()
        self.thread=threading.Thread(target=self.loop.run_forever,daemon=True);self.thread.start()
    def run(self,coro):return asyncio.run_coroutine_threadsafe(coro,self.loop)
    def close(self):
        self.loop.call_soon_threadsafe(self.loop.stop);self.thread.join(timeout=2)
        if not self.thread.is_alive():self.loop.close()

class App:
    def __init__(self,root,account=None,worker=None,ask=None):
        self.root=root;self.account=account or Account();self.worker=worker or Worker();self.ask=ask or messagebox.askyesno
        self.events=queue.Queue();self.busy=False;self.auth=False;self.requested=False;self.closing=False
        self.running_task=None;self.cancel_event=threading.Event();self.offline_operation=False;self.products=[]
        root.title("Roborock Research | Plugin downloader");root.geometry("900x690");root.minsize(700,560)
        outer=ttk.Frame(root,padding=16);outer.pack(fill="both",expand=True)
        ttk.Label(outer,text="Roborock Research",font=("TkDefaultFont",20,"bold")).pack(anchor="w")
        ttk.Label(outer,text="Plugin downloader and offline extraction • No robot commands").pack(anchor="w",pady=(0,12))
        auth=ttk.LabelFrame(outer,text="1   Official account",padding=10);auth.pack(fill="x")
        self.email=tk.StringVar();self.code=tk.StringVar();self.status=tk.StringVar(value="Not signed in")
        self.folder=tk.StringVar(value=str(Path.cwd()/"downloads"))
        ttk.Label(auth,text="Email").grid(row=0,column=0,sticky="w")
        self.email_entry=ttk.Entry(auth,textvariable=self.email);self.email_entry.grid(row=0,column=1,sticky="ew",padx=8)
        self.send=ttk.Button(auth,text="Request code",command=self.request_code);self.send.grid(row=0,column=2,sticky="ew")
        ttk.Label(auth,text="Verification code").grid(row=1,column=0,sticky="w",pady=5)
        self.code_entry=ttk.Entry(auth,textvariable=self.code,show="•");self.code_entry.grid(row=1,column=1,sticky="ew",padx=8)
        self.login_button=ttk.Button(auth,text="Sign in",command=self.login);self.login_button.grid(row=1,column=2,sticky="ew")
        ttk.Label(auth,textvariable=self.status).grid(row=2,column=0,columnspan=2,sticky="w")
        self.logout_button=ttk.Button(auth,text="Sign out",command=self.logout);self.logout_button.grid(row=2,column=2,sticky="ew");auth.columnconfigure(1,weight=1)
        tabs=ttk.Notebook(outer);tabs.pack(fill="both",expand=True,pady=12)
        plugin=ttk.Frame(tabs,padding=10);offline=ttk.Frame(tabs,padding=10)
        tabs.add(plugin,text="Plugin downloader");tabs.add(offline,text="Offline extraction")
        top=ttk.Frame(plugin);top.pack(fill="x")
        self.load_products=ttk.Button(top,text="Load regional catalogue",command=self.load_catalogue);self.load_products.pack(side="left")
        self.filter=tk.StringVar(value="a144");ttk.Label(top,text="Filter:").pack(side="left",padx=(15,3))
        ttk.Entry(top,textvariable=self.filter).pack(side="left",fill="x",expand=True)
        self.filter.trace_add("write",lambda *_:self.render_products())
        frame=ttk.Frame(plugin);frame.pack(fill="both",expand=True,pady=8)
        self.product_list=ttk.Treeview(frame,columns=("model","id"),show="headings",height=7,selectmode="browse")
        self.product_list.heading("model",text="Model");self.product_list.heading("id",text="Product ID");self.product_list.column("id",width=85,stretch=False)
        scroll=ttk.Scrollbar(frame,command=self.product_list.yview);self.product_list.configure(yscrollcommand=scroll.set);scroll.pack(side="right",fill="y")
        self.product_list.pack(side="left",fill="both",expand=True)
        self.product_list.bind("<<TreeviewSelect>>",lambda _:self.controls())
        self.plugin_button=ttk.Button(plugin,text="Download selected plugin",command=self.get_plugin);self.plugin_button.pack(anchor="e")
        ttk.Label(offline,text="Extract the analysis bundle and optional map parser from an existing ZIP. No code execution.",wraplength=620).pack(anchor="w",pady=8)
        self.extract_button=ttk.Button(offline,text="Choose local plugin ZIP…",command=self.choose_extract);self.extract_button.pack(anchor="w")
        bottom=ttk.Frame(outer);bottom.pack(fill="x");ttk.Label(bottom,text="Output folder").pack(side="left")
        ttk.Entry(bottom,textvariable=self.folder).pack(side="left",fill="x",expand=True,padx=8)
        ttk.Button(bottom,text="Browse…",command=self.browse).pack(side="left")
        self.operation=tk.StringVar(value="Ready");ttk.Label(outer,textvariable=self.operation).pack(anchor="w",pady=(5,0))
        self.progress=ttk.Progressbar(outer,mode="determinate");self.progress.pack(fill="x",pady=(8,4))
        logframe=ttk.Frame(outer);logframe.pack(fill="x")
        self.log=tk.Text(logframe,height=5,wrap="word",state="disabled")
        scroll=ttk.Scrollbar(logframe,command=self.log.yview);self.log.configure(yscrollcommand=scroll.set);scroll.pack(side="right",fill="y")
        self.log.pack(side="left",fill="both",expand=True)
        self.cancel=ttk.Button(outer,text="Cancel current operation",command=self.cancel_current);self.cancel.pack(anchor="e",pady=4)
        root.protocol("WM_DELETE_WINDOW",self.close);self.poll_id=root.after(50,self.poll);self.controls()
    def write(self,s):
        self.log.configure(state="normal");self.log.insert("end",str(s)+"\n");self.log.see("end");self.log.configure(state="disabled")
    def controls(self):
        def state(w,on):w.configure(state="normal" if on and not self.busy and not self.closing else "disabled")
        state(self.send,not self.auth and not self.requested);state(self.login_button,self.requested and not self.auth);state(self.logout_button,self.auth or self.requested)
        state(self.load_products,self.auth);state(self.plugin_button,self.auth and bool(self.product_list.selection()));state(self.extract_button,True)
        self.email_entry.configure(state="readonly" if self.auth or self.requested or self.busy else "normal")
        self.cancel.configure(state="normal" if self.busy and not self.closing else "disabled")
    def submit(self,coro,done,label,offline=False):
        if self.busy or self.closing:coro.close();return
        self.busy=True;self.offline_operation=offline;self.cancel_event.clear();self.controls()
        self.progress["value"]=0;self.operation.set(label);self.write(label)
        async def task():
            self.running_task=asyncio.current_task()
            try:
                if self.cancel_event.is_set():coro.close();raise asyncio.CancelledError()
                self.events.put(("done",done,await coro))
            except (Exception,asyncio.CancelledError) as e:self.events.put(("error",type(e).__name__,None))
            finally:self.running_task=None
        self.worker.run(task())
    def poll(self):
        if self.closing:return
        try:
            while True:
                typ,a,b=self.events.get_nowait()
                if typ=="progress":
                    self.progress["value"]=min(100,100*a/b) if b else 0;continue
                self.busy=False
                if typ=="done":
                    try:a(b);self.operation.set("Operation complete")
                    except Exception as e:self.operation.set("Stopped: "+type(e).__name__);self.write(self.operation.get())
                else:
                    msg="Output already exists; no file overwritten." if a=="FileExistsError" else "Cancelled." if self.cancel_event.is_set() else "Stopped: "+a+" — no automatic retry."
                    self.operation.set(msg);self.write(msg)
                    if not self.auth:self.status.set("Verification code requested" if self.requested else "Not signed in")
                self.controls()
        except queue.Empty:pass
        self.poll_id=self.root.after(50,self.poll)
    def report_progress(self,a,b):
        if self.cancel_event.is_set():raise RuntimeError("Cancelled")
        self.events.put(("progress",a,b))
    def request_code(self):
        email=self.email.get().strip()
        if not email:return
        if not self.ask("Official cloud access","Request an email verification code from Roborock? No robot commands will be sent."):return
        self.submit(self.account.request_code(email),self.code_requested,"Requesting verification code…")
    def code_requested(self,_):self.requested=True;self.status.set("Verification code requested")
    def login(self):
        code=self.code.get().strip();self.code.set("")
        if code:self.submit(self.account.login(code),self.signed_in,"Verifying code…")
    def signed_in(self,_):self.auth=True;self.requested=False;self.status.set("Signed in — session in memory only")
    def logout(self):self.submit(self.account.close(),self.signed_out,"Signing out…")
    def signed_out(self,_):
        self.auth=self.requested=False;self.products=[];self.code.set("");self.render_products();self.status.set("Not signed in")
    def load_catalogue(self):self.submit(self.account.products(),self.set_products,"Loading regional product catalogue…")
    def set_products(self,rows):self.products=rows;self.render_products();self.write(f"{len(rows)} products loaded")
    def render_products(self):
        self.product_list.delete(*self.product_list.get_children());q=self.filter.get().casefold().strip()
        for m,p in self.products:
            if q in m.casefold() or q in str(p):self.product_list.insert("","end",values=(m,p))
        items=self.product_list.get_children()
        if len(items)==1:self.product_list.selection_set(items[0])
        self.controls()
    def get_plugin(self):
        sel=self.product_list.selection()
        if not sel:return
        m,p=self.product_list.item(sel[0],"values");p=int(p);target=Path(self.folder.get())/f"{m}-{p}-plugin.zip"
        if target.exists():
            if self.ask("Plugin already exists",f"{target.name} exists. Verify the existing ZIP locally?"):
                async def verify():return await asyncio.to_thread(verify_existing_plugin,target,self.report_progress)
                self.submit(verify(),self.verified_existing,"Verifying existing plugin ZIP…",offline=True);return
            if not self.ask("Save separate copy","Download a numbered copy instead? Existing ZIP will not change."):return
            target=next_copy_path(target)
        elif not self.ask("Download plugin",f"Save {m}, product {p}?"):return
        async def run():
            target.parent.mkdir(parents=True,exist_ok=True)
            return await download(await self.account.plugin_url(p),target,self.report_progress)
        self.submit(run(),self.saved,"Downloading plugin…")
    def verified_existing(self,result):
        self.progress["value"]=100;self.write(f'Existing ZIP retained: {result["path"]}\nBytes: {result["bytes"]}\nSHA-256: {result["sha256"]}\nZIP structure checked; contents/signature not authenticated.')
    def saved(self,result):
        self.progress["value"]=100;self.write(f'Saved: {result["path"]}\nBytes: {result["bytes"]}\nSHA-256: {result["sha256"]}\nKeep proprietary file private.')
    def browse(self):
        path=filedialog.askdirectory()
        if path:self.folder.set(path)
    def choose_extract(self):
        path=filedialog.askopenfilename(filetypes=[("Plugin ZIP","*.zip")])
        if path:self.extract(path)
    def extract(self,path):
        dest=Path(self.folder.get())/(Path(path).stem+"-extracted")
        async def run():return await asyncio.to_thread(extract_bundle,path,dest,self.report_progress)
        self.submit(run(),lambda rows:[self.saved(row) for row in rows],"Extracting analysis files…",offline=True)
    def cancel_current(self):
        self.cancel_event.set()
        if not self.offline_operation:
            def cancel():
                if self.running_task:self.running_task.cancel()
            self.worker.loop.call_soon_threadsafe(cancel)
    def close(self):
        if self.busy:
            self.cancel_current();self.root.after(100,self.close);return
        self.closing=True
        self.root.after_cancel(self.poll_id)
        try:self.worker.run(self.account.close()).result(timeout=3)
        except Exception:pass
        self.worker.close();self.root.destroy()

if __name__=="__main__":
    logging.disable(logging.CRITICAL)
    root=tk.Tk();App(root);root.mainloop()
