"""Account session and safe offline plugin analysis file extraction."""
import hashlib, zipfile
from pathlib import Path
from download_plugin import product_rows, MAX_BYTES, download

class Account:
    def __init__(self,session_factory=None,client_factory=None):
        self.session_factory=session_factory;self.client_factory=client_factory
        self.session=self.client=self.user=None
    async def request_code(self,email):
        if not email.strip():raise ValueError("Email required")
        await self.close()
        if self.session_factory is None:
            import aiohttp
            self.session_factory=lambda:aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=60),trust_env=False)
        if self.client_factory is None:
            from roborock.web_api import RoborockApiClient
            self.client_factory=RoborockApiClient
        self.session=self.session_factory()
        try:
            self.client=self.client_factory(email,session=self.session)
            await self.client.request_code()
        except BaseException:
            await self.close();raise
    async def login(self,code):
        if self.client is None or not code.strip():raise ValueError("Request code first")
        self.user=await self.client.code_login(code.strip())
    def require(self):
        if self.user is None:raise ValueError("Sign in first")
    async def products(self):
        self.require();return product_rows(await self.client.get_products(self.user))
    async def plugin_url(self,pid):
        self.require();return await self.client.download_code(self.user,pid)
    async def close(self):
        s=self.session;self.session=self.client=self.user=None
        if s is not None:await s.close()

def verify_existing_plugin(path,progress=lambda done,total:None):
    path=Path(path);length=path.stat().st_size
    if not 0<length<=MAX_BYTES or not zipfile.is_zipfile(path):raise ValueError("Expected plugin ZIP")
    digest=hashlib.sha256();total=0
    with path.open("rb") as inp:
        while chunk:=inp.read(65536):
            total+=len(chunk)
            if total>MAX_BYTES:raise ValueError("Package too large")
            digest.update(chunk);progress(total,length)
    if total!=length:raise ValueError("File changed during verification")
    return dict(path=str(path),bytes=total,sha256=digest.hexdigest())

def next_copy_path(path):
    path=Path(path)
    for i in range(2,10001):
        p=path.with_name(f"{path.stem}-copy{i}{path.suffix}")
        if not p.exists():return p
    raise FileExistsError("No copy name available")

def extract_bundle(archive,dest,progress=lambda done,total:None):
    """Extract known analysis files only; no arbitrary archive paths or execution."""
    dest=Path(dest);dest.mkdir(parents=True,exist_ok=True)
    wanted={"index.android.bundle":"index.android.bundle","raw/projects_comroborocktanos_parser_workermapparser.jx":"workermapparser.jx"}
    result=[];created=[]
    try:
        with zipfile.ZipFile(archive) as z:
            for source,target in wanted.items():
                matches=[i for i in z.infolist() if i.filename==source]
                if not matches:
                    if source=="index.android.bundle":raise ValueError("Bundle missing")
                    continue
                if len(matches)!=1:raise ValueError("Duplicate member")
                info=matches[0]
                if info.is_dir() or info.file_size>MAX_BYTES:raise ValueError("Invalid member")
                path=dest/target;digest=hashlib.sha256();total=0
                with z.open(info) as inp,path.open("xb") as out:
                    created.append(path)
                    while chunk:=inp.read(65536):
                        total+=len(chunk)
                        if total>MAX_BYTES:raise ValueError("Member too large")
                        out.write(chunk);digest.update(chunk);progress(total,info.file_size)
                if total!=info.file_size:raise ValueError("Incomplete member")
                result.append(dict(path=str(path),bytes=total,sha256=digest.hexdigest()))
        return result
    except BaseException:
        for p in created:p.unlink(missing_ok=True)
        raise
