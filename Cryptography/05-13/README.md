# 05 - 13

- **Category:** Cryptography
- **Platform:** CyberChef / Python
- **Status:** ✅ Solved

---

## 📝 Challenge Overview

> Rotate 13 characters in the alphabet!

---

## 🧠 Solution & Walkthrough

1. **Identify the Cipher:**
   The challenge name "13" explicitly hints at a ROT13 rotation cipher.

2. **Decode via CyberChef / PowerShell:**
   - **CyberChef:** Input `npnqrzl{abg_gbb_onq_bs_n_ceboyrz}` with the **ROT13** recipe.
   - **PowerShell / Python:**
     ```powershell
     python -c "import codecs; print(codecs.decode('npnqrzl{abg_gbb_onq_bs_n_ceboyrz}', 'rot_13'))"
     ```

---

## 🚩 Flag

`academy{not_too_bad_of_a_problem}`

---

## 💡 Key Takeaways

- ROT13 is an inverse cipher of itself ($13 + 13 = 26$), meaning encoding and decoding use the exact same key/operation.
