# 🚩 Code Bandits 1.0 — CTF Writeups

Welcome to my writeup repository for **Code Bandits 1.0**. This repository contains my approach, command sequences, custom scripts, and key takeaways for challenges across General Skills, Cryptography, Web Exploitation, Forensics, and Reverse Engineering.

---

## 📊 Challenge Overview

| Category                | Challenge Name                                                       | Concepts / Tools Used                     |   Status  |
| :---------------------- | :------------------------------------------------------------------- | :---------------------------------------- | :-------: |
| **General Skills**      | [Obedient Cat](./General-Skills/01-Obedient-Cat/)                    | File downloading, file inspection         |  ✅ Solved |
| **General Skills**      | [Python Wrangling](./General-Skills/02-Python-Wrangling/)            | CLI arguments, Python decryption          | ⬜ Pending |
| **General Skills**      | [Tab Tab Attack](./General-Skills/03-Tab-Tab-Attack/)                | `unzip`, Tab completion, ELF execution    | ⬜ Pending |
| **Cryptography**        | [Mod 26](./Cryptography/04-Mod-26/)                                  | ROT13 cipher, `tr`                        | ⬜ Pending |
| **Cryptography**        | [13](./Cryptography/05-13/)                                          | Substitution ciphers, Python `codecs`     | ⬜ Pending |
| **Cryptography**        | [caesar](./Cryptography/06-Caesar/)                                  | Shift cipher brute-force, Python script   | ⬜ Pending |
| **Web Exploitation**    | [GET aHEAD](./Web-Exploitation/07-GET-aHEAD/)                        | HTTP request methods, `curl -I`           | ⬜ Pending |
| **Web Exploitation**    | [Inspect Element](./Web-Exploitation/08-Inspect-Element/)            | DevTools, HTML/CSS asset inspection       | ⬜ Pending |
| **Web Exploitation**    | [Cookies](./Web-Exploitation/09-Cookies/)                            | Session cookies, Cookie tampering         | ⬜ Pending |
| **Forensics**           | [Information](./Forensics/10-Information/)                           | EXIF metadata, Base64 decoding            | ⬜ Pending |
| **Forensics**           | [tunnel vision](./Forensics/11-Tunnel-Vision/)                       | File signatures, Hex editing, BMP headers | ⬜ Pending |
| **Reverse Engineering** | [Vault-door-training](./Reverse-Engineering/12-Vault-Door-Training/) | Java source code analysis, Decompilation  | ⬜ Pending |

---

## 🛠️ Tools & Prerequisites

* **Primary OS:** Windows 10/11
* **Optional Linux Environment:** WSL2 / Ubuntu
* **Languages:** Python 3, Bash, Java
* **CLI Utilities:** `wget`, `curl`, `exiftool`, `base64`, `unzip`, `tr`
* **Analysis Tools:** Web Browser Developer Tools, Hex Editor ([hexed.it](https://hexed.it))

> **Note:** The challenges were primarily solved on Windows. Linux/WSL2 tools may be used where they provide a convenient alternative or are specifically relevant to a challenge.

---

## 📂 Repository Structure

Each challenge directory contains:

* `README.md` — Detailed breakdown including **Challenge Description**, **Step-by-Step Solution**, **Flag**, and **Key Learnings**.
* Screenshots documenting important steps and successful submissions.
* Exploit/solution scripts (`solve.py` or Bash scripts) where applicable.

---

## 🎯 Progress

**1 / 12 challenges completed**

The remaining challenges will be documented as they are solved.
