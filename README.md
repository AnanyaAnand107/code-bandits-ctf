# 🚩 Code Bandits 1.0 — CTF Writeups

Welcome to my writeup repository for **Code Bandits 1.0**. This repository contains my approach, command sequences, custom scripts, and key takeaways for challenges across General Skills, Cryptography, Web Exploitation, Forensics, and Reverse Engineering.

---

## 📊 Challenge Overview

| Category | Challenge Name | Concepts / Tools Used | Status |
| :--- | :--- | :--- | :---: |
| **General Skills** | [Obedient Cat](./General-Skills/01-Obedient-Cat/) | `wget`, `cat`, Linux CLI | ✅ Solved |
| **General Skills** | [Python Wrangling](./General-Skills/02-Python-Wrangling/) | CLI arguments, Python decryption | ✅ Solved |
| **General Skills** | [Tab Tab Attack](./General-Skills/03-Tab-Tab-Attack/) | `unzip`, Tab completion, ELF execution | ✅ Solved |
| **Cryptography** | [Mod 26](./Cryptography/04-Mod-26/) | ROT13 cipher, `tr` | ✅ Solved |
| **Cryptography** | [13](./Cryptography/05-13/) | Substitution ciphers, Python `codecs` | ✅ Solved |
| **Cryptography** | [caesar](./Cryptography/06-Caesar/) | Shift cipher brute-force, Python script | ✅ Solved |
| **Web Exploitation** | [GET aHEAD](./Web-Exploitation/07-GET-aHEAD/) | HTTP request methods, `curl -I` | ✅ Solved |
| **Web Exploitation** | [Inspect Element](./Web-Exploitation/08-Inspect-Element/) | DevTools, HTML/CSS asset inspection | ✅ Solved |
| **Web Exploitation** | [Cookies](./Web-Exploitation/09-Cookies/) | Session cookies, Cookie tampering | ✅ Solved |
| **Forensics** | [Information](./Forensics/10-Information/) | EXIF metadata, Base64 decoding | ✅ Solved |
| **Forensics** | [tunnel vision](./Forensics/11-Tunnel-Vision/) | File signatures, Hex editing, BMP headers | ✅ Solved |
| **Reverse Engineering** | [Vault-door-training](./Reverse-Engineering/12-Vault-Door-Training/) | Java source code analysis, Decompilation | ✅ Solved |

---

## 🛠️ Tools & Prerequisites

* **OS:** Linux (Ubuntu / Kali) or WSL2
* **Languages:** Python 3, Bash, Java
* **CLI Utilities:** `wget`, `curl`, `exiftool`, `base64`, `unzip`, `tr`
* **Analysis Tools:** Web Browser Developer Tools, Hex Editor ([hexed.it](https://hexed.it))

---

## 📂 Repository Structure

Each challenge directory contains:
- `README.md`: Detailed breakdown including **Challenge Description**, **Step-by-Step Solution**, and **Key Learnings**.
- Exploit scripts (`solve.py` or bash scripts) where applicable.
