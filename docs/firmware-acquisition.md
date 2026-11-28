# Firmware acquisition (experimental)

Plugin packages contain mobile application code, not the robot's installed firmware. The official APK 4.76.08 classes4.dex includes the path `ota/firmware/{duid}/updatev2`. The same read-only request is implemented by [python-roborock OtaApi](https://github.com/Python-roborock/python-roborock/blob/main/roborock/web_api/ota.py). The public FirmwareInfo model contains version/current version, updatable, release notes/date and force-update fields; no package URL is established. Raw result keys are checked only for explicitly named HTTPS URL candidates. The helper is **not a proven firmware downloader** until live retrieval succeeds.

Use the [plugin download setup](plugin-download.md) to create the virtual environment and install dependencies (Python 3.11+). Windows:

```powershell
.\.venv\Scripts\python.exe tools/get_firmware.py --model a144
```

Metadata only by default. It logs into your own official account, selects a registered device, requests its available firmware metadata, prints a limited set of non-secret fields, and stops. A robot removed from the official account might not appear; **do not re-pair or re-enable cloud access just for this research**. No robot-side contact or upgrade is requested.

To attempt acquisition only if the available version matches the desired version:

```powershell
.\.venv\Scripts\python.exe tools/get_firmware.py --model a144 --version 02.52.86 --download
```

This may stop because no URL is exposed, or because that version is no longer offered. No automatic retries, no guessing historical URLs, no beta enrollment. If you already have a legitimately obtained authorised HTTPS package URL, use:

```powershell
.\.venv\Scripts\python.exe tools/get_firmware.py --from-url --model a144 --version 02.52.86
```

The URL is entered locally and hidden. Linux/macOS substitute `.venv/bin/python`. URL mode does not authenticate or discover device information. In either acquisition mode explicit confirmation is required. Download is in a separate HTTPS session with no account token, bounded to 2 GiB; no overwrite, partial cleanup, SHA-256 output. A successful binary download does **not** verify authenticity, model, version, content or signature. The output is labelled candidate and never executed, extracted or flashed. Unknown/unsupported packages must remain offline.

Keep packages, credentials, signed URLs and device identifiers private. Share only non-sensitive model/version information, hash and independently written analysis. Observe applicable rights and terms. If the endpoint only returns metadata, report that limitation; no update should be triggered to obtain a URL. The code uses a private library request helper, so API compatibility may change. Live retrieval remains untested.

## Offline firmware analysis plan

Once a package is lawfully acquired: hash and identify container type; inspect manifest, signatures and partition structure without execution; identify architecture, filesystem format, libraries and services. Distinguish encrypted/signed containers from readable data. Do not modify firmware or disable verification. Actual firmware analysis has not started.
