"""Synthetic network and real-Tk integration tests; no official account access."""
import asyncio, hashlib, io, os, sys, tempfile, time, unittest, zipfile
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from plugin_acquisition import Account,download,extract_bundle,verify_existing_plugin,next_copy_path

def zip_bytes():
    b=io.BytesIO()
    with zipfile.ZipFile(b,"w") as z:
        z.writestr("index.android.bundle",b"bundle")
        z.writestr("raw/projects_comroborocktanos_parser_workermapparser.jx",b"parser")
        z.writestr("../../escape",b"bad")
    return b.getvalue()
class Response:
    def __init__(self,data=b"",status=200,headers=None,length=None):
        self.data=data;self.content=self;self.status=status;self.headers=headers or {};self.content_length=len(data) if length is None else length
    async def __aenter__(self):return self
    async def __aexit__(self,*a):pass
    async def iter_chunked(self,n):
        for i in range(0,len(self.data),n):yield self.data[i:i+n]
class Session:
    def __init__(self,responses=()):self.responses=list(responses);self.closed=False;self.calls=[]
    async def __aenter__(self):return self
    async def __aexit__(self,*a):await self.close()
    async def close(self):self.closed=True
    def get(self,url,**kw):self.calls.append((url,kw));return self.responses.pop(0)
class Client:
    def __init__(self,email,session):pass
    async def request_code(self):pass
    async def code_login(self,code):return object()
    async def get_products(self,user):return NS(category_detail_list=[NS(product_list=[NS(model="roborock.vacuum.a144",id=146),NS(model="roborock.vacuum.a15",id=7),NS(model="../bad",id=2)])])
    async def download_code(self,user,pid):return "https://example.test/plugin"

class BackendTests(unittest.IsolatedAsyncioTestCase):
    async def test_account(self):
        s=Session();a=Account(lambda:s,Client)
        await a.request_code("test@example.test");await a.login("123456")
        self.assertEqual(len(await a.products()),2);self.assertEqual(await a.plugin_url(146),"https://example.test/plugin")
        await a.close();self.assertTrue(s.closed);self.assertIsNone(a.user)
    async def test_redirect_hash_and_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            data=zip_bytes();s=Session([Response(status=302,headers={"Location":"/package"}),Response(data)])
            p=Path(d)/"a.zip";progress=[]
            out=await download("https://example.test/start",p,lambda a,b:progress.append((a,b)),lambda:s)
            self.assertEqual(out["sha256"],hashlib.sha256(data).hexdigest());self.assertEqual(progress[-1],(len(data),len(data)));self.assertEqual(s.calls[1][0],"https://example.test/package")
            with self.assertRaises(FileExistsError):await download("https://example.test/start",p,session_factory=lambda:Session([Response(data)]))
    async def test_invalid_and_partial(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.zip"
            for resp in [Response(b"not zip"),Response(zip_bytes(),length=len(zip_bytes())+1)]:
                with self.assertRaises(ValueError):await download("https://example.test/start",p,session_factory=lambda:Session([resp]))
                self.assertFalse(p.exists())
    async def test_cancel(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.zip"
            def stop(*a):raise asyncio.CancelledError
            with self.assertRaises(asyncio.CancelledError):await download("https://example.test/start",p,stop,lambda:Session([Response(zip_bytes())]))
            self.assertFalse(p.exists())
    async def test_http_redirect(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):await download("https://example.test/start",Path(d)/"a.zip",session_factory=lambda:Session([Response(status=302,headers={"Location":"http://example.test/file"})]))
    def test_extraction_whitelist(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"a.zip").write_bytes(zip_bytes());rows=extract_bundle(p/"a.zip",p/"out")
            self.assertEqual(len(rows),2);self.assertEqual((p/"out/index.android.bundle").read_bytes(),b"bundle");self.assertFalse((p/"escape").exists())
            with self.assertRaises(FileExistsError):extract_bundle(p/"a.zip",p/"out")
    def test_extraction_cleanup(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"a.zip").write_bytes(zip_bytes());(p/"out").mkdir();(p/"out/workermapparser.jx").write_bytes(b"existing")
            with self.assertRaises(FileExistsError):extract_bundle(p/"a.zip",p/"out")
            self.assertFalse((p/"out/index.android.bundle").exists());self.assertEqual((p/"out/workermapparser.jx").read_bytes(),b"existing")
    def test_existing_file(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.zip";data=zip_bytes();p.write_bytes(data)
            self.assertEqual(verify_existing_plugin(p)["sha256"],hashlib.sha256(data).hexdigest())
            self.assertEqual(next_copy_path(p).name,"a-copy2.zip");next_copy_path(p).write_bytes(data);self.assertEqual(next_copy_path(p).name,"a-copy3.zip")

@unittest.skipUnless(os.environ.get("DISPLAY") or sys.platform=="win32","Tk display required")
class GuiTests(unittest.TestCase):
    def setUp(self):
        import tkinter as tk
        from research_gui import App
        self.tmp=tempfile.TemporaryDirectory();self.root=tk.Tk();self.root.withdraw()
        self.app=App(self.root,Account(Session,Client),ask=lambda *a:True);self.app.folder.set(self.tmp.name)
    def tearDown(self):
        self.wait();self.app.close();self.tmp.cleanup()
    def wait(self):
        end=time.monotonic()+5
        while self.app.busy and time.monotonic()<end:self.root.update();time.sleep(.01)
        self.root.update();self.assertFalse(self.app.busy)
    def sign_in(self):
        a=self.app;a.email.set("test@example.test");a.send.invoke();self.wait()
        a.code.set("123456");a.login_button.invoke();self.wait();self.assertTrue(a.auth);self.assertEqual(str(a.email_entry["show"]),"");self.assertEqual(a.code.get(),"")
        a.load_products.invoke();self.wait();self.assertEqual(len(a.product_list.selection()),1)
    def test_gui_download_extract_logout(self):
        self.sign_in();a=self.app
        async def simulated(url,path,progress):return await download(url,path,progress,lambda:Session([Response(zip_bytes())]))
        with patch("research_gui.download",simulated):
            a.plugin_button.invoke();self.wait()
            p=Path(self.tmp.name)/"roborock.vacuum.a144-146-plugin.zip";self.assertTrue(p.exists())
            a.extract(str(p));self.wait();self.assertTrue((p.parent/(p.stem+"-extracted")/"index.android.bundle").exists())
        a.logout_button.invoke();self.wait();self.assertFalse(a.auth)
    def test_gui_duplicate(self):
        self.sign_in();a=self.app;p=Path(self.tmp.name)/"roborock.vacuum.a144-146-plugin.zip";p.write_bytes(zip_bytes())
        with patch.object(a.account,"plugin_url",side_effect=AssertionError("Unexpected request")):
            a.plugin_button.invoke();self.wait()
        self.assertIn("Existing ZIP retained",a.log.get("1.0","end"));self.assertTrue(a.auth)
        a.ask=lambda title,*_:title=="Save separate copy"
        async def simulated(url,path,progress):return await download(url,path,progress,lambda:Session([Response(zip_bytes())]))
        with patch("research_gui.download",simulated):
            a.plugin_button.invoke();self.wait()
        self.assertTrue(p.with_name(p.stem+"-copy2.zip").exists())
