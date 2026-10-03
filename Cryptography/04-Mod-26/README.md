# 04 - Mod 26

- **Category:** Cryptography
- **Platform:** Windows (PowerShell / Python 3)
- **Status:** ✅ Solved

---

## 📝 Challenge Overview

---

## 🧠 Solution & Walkthrough

1. **Identify the Cipher:**
   The title "Mod 26" refers to arithmetic modulo 26, which forms the basis of the **ROT13** substitution cipher ($13 \equiv 26 / 2$).

2. **Decode via PowerShell / Python:**
   Using Python's built-in `codecs` library:

   ```powershell
   python -c "import codecs; print(codecs.decode('cvpbPGS{r34q1at_u43q_bd1337_71337133}', 'rot_13'))"

OR
2. **Decode via CyberChef:**
   - Opened [CyberChef](https://gchq.github.io/CyberChef/).
   - Pasted `cvpbPGS{r34q1at_u43q_bd1337_71337133}` into the **Input** pane.
   - Dragged the **ROT13** operation from the Operations list into the **Recipe** pane.
   - The plaintext flag immediately appeared in the **Output** pane.
---

## 🚩 Flag

`academy{next_time_I'll_try_2_rounds_of_rot13_5c5f5b36}`

---
