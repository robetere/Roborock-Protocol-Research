#!/usr/bin/env python3
"""Read-only firmware metadata discovery and opt-in package acquisition.

No robot RPCs, upgrade calls, beta enrollment, flashing or credential storage.
A package URL is not guaranteed by the official firmware metadata endpoint.
"""
import argparse
import asyncio
import getpass
import hashlib
import logging
from pathlib import Path
import re
from urllib.parse import urlsplit, urljoin

MAX_BYTES = 2 * 1024**3
URL_KEYS = {"firmwareurl", "firmwaredownloadurl", "packageurl", "otapackageurl", "otadownloadurl", "downloadurl"}
META_KEYS = {"version", "currentversion", "updatable", "releasetime", "forceupdate"}

def https_url(value):
    if not isinstance(value, str):
        return False
    try:
        u = urlsplit(value)
        return u.scheme == "https" and bool(u.hostname) and not u.username and not u.password and not u.fragment
    except ValueError:
        return False

def candidate_urls(result):
    # Inspect direct keys only. Nested release objects require further evidence.
    # A named URL is a candidate, not proof of a firmware package.
    if not isinstance(result, dict):
        return []
    return list(dict.fromkeys(v for k,v in result.items()
        if isinstance(k,str) and re.sub(r"[^a-z]","",k.lower()) in URL_KEYS and https_url(v)))

def safe_label(value):
    return isinstance(value,str) and bool(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,100}",value))

def metadata(result):
    if not isinstance(result,dict):
        return {}
    return {k:v for k,v in result.items() if isinstance(k,str)
        and re.sub(r"[^a-z]","",k.lower()) in META_KEYS
        and (type(v) is bool or safe_label(v))}

async def discover(model):
    import aiohttp
    from roborock.web_api import RoborockApiClient
    print("Official Roborock account metadata only; no robot commands or update.")
    if input("Continue? [y/N] ").strip().lower() != "y":
        return None, []
    email=getpass.getpass("Official account email (hidden): ").strip()
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=60),trust_env=False) as session:
        client=RoborockApiClient(email,session=session)
        await client.request_code()
        user=await client.code_login(getpass.getpass("Email verification code (hidden): ").strip())
        home=await client.get_home_data_v3(user)
        choices=[]
        for device,product in home.device_products.values():
            name=product.model
            if not safe_label(name):
                continue
            if model and model.casefold() not in (name.casefold(),name.rsplit(".",1)[-1].casefold()):
                continue
            choices.append((device,name))
        if not choices:
            print("No matching registered device. No pairing or reassignment attempted.")
            return None,[]
        for i,(device,name) in enumerate(choices,1):
            print(f"{i}. {name}  installed/cached version: {device.fv if safe_label(device.fv) else 'unknown'}")
        choice=1 if len(choices)==1 else int(input("Select device number: "))
        if not 1<=choice<=len(choices):
            raise ValueError("Invalid selection")
        device,name=choices[choice-1]
        # Same read-only request as OtaApi.get_firmware_info; raw response inspected
        # in memory because FirmwareInfo drops unknown fields. Private API may change.
        if not safe_label(device.duid):
            raise ValueError("Unexpected device ID format")
        path=f"/ota/firmware/{device.duid}/updatev2"
        params={"lang":"en"}
        request=client._rriot_request(user,path,params=params)
        response=await request.request("get",path,params=params)
        if not isinstance(response,dict) or not response.get("success"):
            raise RuntimeError("Metadata request failed")
        result=response.get("result")
        if not isinstance(result,dict):
            raise ValueError("Unexpected metadata response")
        meta=metadata(result)
        print("Metadata:",meta)
        urls=candidate_urls(result)
        print("Recognised HTTPS URL candidates:",len(urls))
        # Do not return device identifier, credentials, signed metadata or raw JSON.
        version=meta.get("version")
        return (name,version if safe_label(version) else "unverified"),urls

async def save_package(url, target):
    import aiohttp
    digest=hashlib.sha256()
    total=0
    created=complete=False
    try:
        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=900),trust_env=False) as session:
            for _ in range(6):
                if not https_url(url):
                    raise ValueError("Expected HTTPS URL")
                async with session.get(url,allow_redirects=False) as response:
                    if response.status in (301,302,303,307,308):
                        url=urljoin(url,response.headers["Location"])
                        continue
                    if response.status!=200:
                        raise RuntimeError("Download rejected")
                    if response.content_length and response.content_length>MAX_BYTES:
                        raise ValueError("Package too large")
                    content_type=response.headers.get("Content-Type","").lower()
                    if any(x in content_type for x in ("text/html","application/json","text/plain")):
                        raise ValueError("Response is not a binary package candidate")
                    with target.open("xb") as out:
                        created=True
                        async for chunk in response.content.iter_chunked(65536):
                            total+=len(chunk)
                            if total>MAX_BYTES:
                                raise ValueError("Package too large")
                            digest.update(chunk)
                            out.write(chunk)
                    if not total:
                        raise ValueError("Empty download")
                    complete=True
                    print("Saved candidate:",target)
                    print("Bytes:",total)
                    print("SHA-256:",digest.hexdigest())
                    print("Package identity, version and signature NOT verified.")
                    return
            raise RuntimeError("Too many redirects")
    finally:
        if created and not complete:
            target.unlink(missing_ok=True)

async def main(args):
    logging.disable(logging.CRITICAL)
    if args.from_url:
        if not safe_label(args.model) or not safe_label(args.version):
            raise ValueError("Provide --model and --version labels for URL acquisition")
        if input("Use a firmware URL you are authorised to access? [y/N] ").strip().lower()!="y":
            return
        urls=[getpass.getpass("Official/authorised HTTPS package URL (hidden): ").strip()]
        identity=(args.model,args.version)
    else:
        identity,urls=await discover(args.model)
        if not identity:
            return
        if args.version and identity[1]!=args.version:
            print("Available version does not match requested version. Stopping.")
            return
        if not args.download:
            print("Metadata-only mode. No package downloaded.")
            return
    if not urls:
        print("No package URL exposed by recognised fields. No update triggered; stopping.")
        return
    if any(not https_url(u) for u in urls):
        raise ValueError("Invalid URL")
    # Host shown only locally; no signed query, path or device identifier printed.
    for i,url in enumerate(urls,1):
        print(f"{i}. HTTPS candidate")
    choice=1 if len(urls)==1 else int(input("Select URL candidate number: "))
    if not 1<=choice<=len(urls):
        raise ValueError("Invalid selection")
    if input(f"Save unverified package candidate for {identity[0]} {identity[1]}? [y/N] ").strip().lower()!="y":
        return
    args.output.mkdir(parents=True,exist_ok=True)
    target=args.output/f"{identity[0]}-{identity[1]}-candidate.bin"
    await save_package(urls[choice-1],target)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model")
    parser.add_argument("--version",help="Require available version to match; label only in URL mode")
    parser.add_argument("--download",action="store_true",help="Allow opt-in download if metadata contains a candidate URL")
    parser.add_argument("--from-url",action="store_true",help="Enter an already authorised package URL; no account login")
    parser.add_argument("--output",type=Path,default=Path("downloads/firmware"))
    try:
        asyncio.run(main(parser.parse_args()))
    except KeyboardInterrupt:
        print("Cancelled.")
        raise SystemExit(130)
    except Exception as exc:
        print("Stopped:",type(exc).__name__,"- no automatic retry.")
        raise SystemExit(1)
