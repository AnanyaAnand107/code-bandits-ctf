# 03 - Tab Tab Attack

- **Category:** General Skills
- **Platform:** Windows (PowerShell / WSL) / Linux
- **Status:** ✅ Solved

---

## 📝 Challenge Overview

> You are provided with a compressed archive containing deeply nested folders. Your task is to navigate down to the deepest directory and execute the binary file found inside to obtain the flag.

---

## 🧠 Solution & Walkthrough

1. **Unpack the Archive:**
   Extract the nested archive to the current working directory.
   
   *PowerShell:*
   ```powershell
   Expand-Archive -Path Add2WithPlanned.zip -DestinationPath .
