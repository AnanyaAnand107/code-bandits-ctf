# 04 - Mod 26

- **Category:** Cryptography
- **Platform:** Windows (PowerShell / Python 3)
- **Status:** ✅ Solved

---

## 📝 Challenge Overview

> Cryptography can be easy, do you know what ROT13 is?
> 
> `cvpbPGS{r34q1at_u43q_bd1337_71337133}`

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
