# 🛡️ Malware Static Analyzer (Python)

A complete offline static analysis tool for inspecting files and surfacing potential malware indicators without execution.

## ✨ Features
- Hashing (MD5/SHA1/SHA256)
- File type detection (PE/ELF/Mach-O and MIME)
- Shannon entropy calculation
- Optional PE metadata extraction (imports, sections, entry point)
- Optional string extraction and heuristic indicators
- JSON report export

## 📦 Project Structure
```
malware_static_analyzer/
  analyzer.py
  cli.py
  indicators.py
  report.py
  utils.py
main.py
```

## 🚀 Quick Start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python main.py /path/to/sample.exe --strings
```

## 📝 Example
```bash
python main.py samples/suspicious.bin --strings --output reports/suspicious.json
```

## ⚠️ Disclaimer
This project is for educational and defensive analysis only. Do not use it for illegal activities.
