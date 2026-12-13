# Environment and credential hygiene — 2026-12-13

**Branch:** `001`. This note records the Python environment and the SSH
credential state. No secret value is written here.

## 1. Python environment

Rebuilt at the chat root (not inside the repository, never committed):

```
python3 -m venv .venv
.venv/bin/pip install numpy "opencv-python-headless>=4.9" PyMuPDF \
    rapidocr-onnxruntime Pillow
```

| Package | Version used |
|---|---|
| Python | 3.12.3 |
| numpy | 2.5.5 |
| opencv-python-headless | 5.1.0.95 |
| PyMuPDF | 2.2 |
| rapidocr-onnxruntime | 1.4.4 |
| onnxruntime | 1.32.0 |

`opencv-python` (the GUI build) was installed as a dependency of RapidOCR and
then removed: it needs `libxcb.so.1`, which this sandbox does not have. Use
`opencv-python-headless` only.

The repository tests that need no third-party package run with the system
`python3`:

```
python3 tools/test_no_fabrication.py
python3 tools/test_readorder_regression.py
```

The benchmark and the manifest regeneration need the venv:

```
.venv/bin/python work001/tools/benchmark_six_pages.py
.venv/bin/python work001/tools/recovery_readorder.py --out archive_recovery --redo
.venv/bin/python work001/tools/recovery_verify_addresses.py --out archive_recovery
```

## 2. SSH credentials

A new ed25519 deploy key was generated for this session, registered with write
access on `vishnubedi3/Yerbherghom` (title `freebuff-session6`, id 173068360),
and used for the push `de31262..cc0bc42`. The private key is outside the
repository (`/tmp/sshkey/`) and is not committed.

Two older deploy keys were still authorised although their private halves no
longer exist in this sandbox. Both were removed after the push:

| Key id | Title | State |
|---|---|---|
| 173020371 | `deploy-key-001` | deleted (orphaned) |
| 173047045 | `freebuff-session5` | deleted (orphaned) |
| 173068360 | `freebuff-session6` | active, used for this session's push |

Rules kept:

- No private key, token or password is in the repository or in this report.
- No credential is printed in a log or a command output.
- The deploy key is scoped to one repository and only as broad as the push
  needs (write). It is not an account key.
- Obsolete keys are removed rather than left enabled.

## 3. Reproducibility limit

The virtual environment is not committed, by rule. A later session must rebuild
it with the commands above. Model weights come with the `rapidocr-onnxruntime`
wheel; no separate download was made.
