#!/usr/bin/env python3
"""Download a model plugin using your own official Roborock account. No robot commands."""
import argparse, asyncio, getpass, hashlib, logging, re, zipfile
from pathlib import Path
from urllib.parse import urlsplit, urljoin

MAX_BYTES = 200 * 1024 * 1024

def product_rows(products):
    rows = set()
    for cat in products.category_detail_list:
        for p in cat.product_list:
            if not isinstance(p.model,str) or not re.fullmatch(r"roborock\.[A-Za-z0-9_.-]{1,100}",p.model):
                continue
            if p.id is None or isinstance(p.id,bool):
                continue
            try:
                pid = int(p.id)
            except (ValueError,TypeError):
                continue
            if pid > 0:
                rows.add((p.model,pid))
    return sorted(rows)

def matching(rows, model=None, product_id=None):
    q = model.strip().casefold() if model else None
    return [(m,p) for m,p in rows if (q is None or q in (m.casefold(),m.rsplit(".",1)[-1].casefold())) and (product_id is None or p==product_id)]

async def download(url, output, progress=lambda done,total: None, session_factory=None):
    import aiohttp
    if session_factory is None:
        session_factory=lambda: aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=180),trust_env=False)
    async with session_factory() as session:
        for _ in range(6):
            u=urlsplit(url)
            if u.scheme!="https" or not u.hostname or u.username or u.password:
                raise ValueError("Unsafe download URL")
            async with session.get(url,allow_redirects=False) as response:
                if response.status in (301,302,303,307,308):
                    url=urljoin(url,response.headers["Location"])
                    continue
                if response.status!=200:
                    raise RuntimeError("Download rejected")
                if response.content_length and response.content_length>MAX_BYTES:
                    raise ValueError("Plugin too large")
                total=0
                digest=hashlib.sha256()
                created=complete=False
                try:
                    with output.open("xb") as f:
                        created=True
                        async for chunk in response.content.iter_chunked(65536):
                            total+=len(chunk)
                            if total>MAX_BYTES:
                                raise ValueError("Plugin too large")
                            f.write(chunk)
                            digest.update(chunk)
                        progress(total,response.content_length)
                    if not total or (response.content_length is not None and total!=response.content_length) or not zipfile.is_zipfile(output):
                        raise ValueError("Expected ZIP package")
                    complete=True
                finally:
                    if created and not complete:
                        output.unlink(missing_ok=True)
                print("Saved:",output)
                print("Bytes:",total)
                print("SHA-256:",digest.hexdigest())
                return {'path':str(output),'bytes':total,'sha256':digest.hexdigest()}
        raise RuntimeError("Too many redirects")

async def main(args):
    import aiohttp
    from roborock.web_api import RoborockApiClient
    logging.disable(logging.CRITICAL)
    print("Uses official Roborock cloud, not a local server. No robot commands.")
    if input("Continue? [y/N] ").strip().lower()!="y":
        return
    email=getpass.getpass("Official Roborock account email (hidden): ").strip()
    if not email:
        raise ValueError("Email required")
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=60),trust_env=False) as session:
        client=RoborockApiClient(email,session=session)
        await client.request_code()
        user=await client.code_login(getpass.getpass("Email verification code (hidden): ").strip())
        matches=matching(product_rows(await client.get_products(user)),args.model,args.product_id)
        if not matches:
            print("No matching product in regional catalogue. Try --list.")
            return
        for i,(model,pid) in enumerate(matches,1):
            print(f"{i}. {model}  product ID {pid}")
        if args.list:
            return
        choice=1 if len(matches)==1 else int(input("Select row number: "))
        if not 1<=choice<=len(matches):
            raise ValueError("Invalid selection")
        model,pid=matches[choice-1]
        if input(f"Download {model} (product {pid})? [y/N] ").strip().lower()!="y":
            return
        args.output.mkdir(parents=True,exist_ok=True)
        output=args.output/f"{model}-{pid}-plugin.zip"
        if output.exists():
            raise FileExistsError("Output exists")
        url=await client.download_code(user,pid)
    await download(url,output)
    print("Keep proprietary packages local; share original findings and hashes only.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model",help="Full model or exact suffix, e.g. a144")
    parser.add_argument("--product-id",type=int)
    parser.add_argument("--list",action="store_true",help="List regional products, no download")
    parser.add_argument("--output",type=Path,default=Path("downloads"))
    try:
        asyncio.run(main(parser.parse_args()))
    except KeyboardInterrupt:
        print("Cancelled.")
        raise SystemExit(130)
    except Exception as exc:
        print("Stopped:",type(exc).__name__,"- no automatic retry.")
        raise SystemExit(1)
