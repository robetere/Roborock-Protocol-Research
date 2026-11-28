# Download model-specific plugins

Uses the official cloud product catalogue and plugin endpoint through python-roborock. The original a144-only script successfully retrieved product 146. This generic revision accepts exact models from the returned regional catalogue; live retrieval for other models and this revision remains untested.

## Desktop GUI (Windows PowerShell)

```powershell
git clone https://github.com/robetere/Roborock-Protocol-Research.git
cd Roborock-Protocol-Research
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r tools/requirements.txt
.\.venv\Scripts\python.exe tools/research_gui.py
```

For an existing clone, run `git pull` instead of cloning. On Linux/macOS use `.venv/bin/python tools/research_gui.py` (Tkinter may need to be installed via your OS). Enter your official email and verification code locally, load the regional catalogue and filter by model or product ID. Choose an output folder and download; if the ZIP already exists, verify it locally or save a numbered copy. Offline extraction needs no login and extracts only the known analysis bundle and optional map parser. SHA-256 hashes are shown; no credentials or proprietary packages are committed. The test builds were exercised on Windows by the project owner; the plugin-only revision requires a final Windows smoke test.

## CLI — Windows (PowerShell)
```powershell
git clone https://github.com/robetere/Roborock-Protocol-Research.git
cd Roborock-Protocol-Research
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r tools/requirements.txt
.\.venv\Scripts\python.exe tools/download_plugin.py --list
.\.venv\Scripts\python.exe tools/download_plugin.py --model a144
```

## Linux / macOS
```bash
git clone https://github.com/robetere/Roborock-Protocol-Research.git
cd Roborock-Protocol-Research
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/requirements.txt
.venv/bin/python tools/download_plugin.py --model roborock.vacuum.a15
```

Python 3.11+ required. S7 command is an example, not a verified download. Omit --model to select interactively, use --product-id to disambiguate, --list to list without downloading, --output for another directory. Each invocation authenticates separately.

Confirm cloud access, enter your official account email and email verification code locally (hidden), choose a product and confirm download. Do not use a LocalRock PIN. No robot pairing, camera requests or credential persistence. The download uses a separate HTTPS session without the account token, a 200 MiB bound, ZIP validation and SHA-256 hashing. The CLI does not execute or extract the bundle; the GUI offers separate, offline extraction. A hash is not signature verification. Existing files are not overwritten.

Output: downloads/<model>-<product-id>-plugin.zip. **Do not commit or attach the package to this public repository.** Share factual findings, hashes, evidence references and synthetic examples. Check applicable terms and law. API access and regional availability may vary. No root, ADB or access-control bypass needed.
