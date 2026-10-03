# 🐍 Python Wrangling

## Challenge Information

| Field | Details |
|---|---|
| **Category** | General Skills |
| **Challenge ID** | 166 |
| **Focus** | Python scripts, command-line arguments, and decryption |
| **Platform** | CyLab Security Academy / picoCTF |
| **Environment** | Windows |

---

## 🎯 Objective

The objective of this challenge is to use the provided Python script to decrypt an encrypted flag file.

The challenge involves:

- Running a Python script from the command line
- Passing command-line arguments to the script
- Installing a required Python dependency
- Reading the password from the provided password file
- Decrypting the encrypted flag

---

## 📁 Files Provided

The challenge provides three files:

```text
ende.py
flag.txt.en
password.txt

🔎 Approach
Step1: Downloaded ende.py, flag.txt.en, and password.txt and placed them in the same folder.
Check that Python was installed using python --version.

Step2: Run the decryption command:

python ende.py -d flag.txt.en
The script initially showed a ModuleNotFoundError because the cryptography package was missing.

Step3: Installed the required package:

python -m pip install cryptography
Ran the decryption command again.

Step4: Get the password from password.txt

Step5: Entered the password when prompted by the script.
The script successfully decrypted flag.txt.en and displayed the flag.

Commands Used
# Check Python version
python --version

# Install the required cryptography package
python -m pip install cryptography

# Verify the installation
python -c "from cryptography.fernet import Fernet; print('cryptography installed successfully')"

# Display the password
type password.txt

# Decrypt the encrypted flag
python ende.py -d flag.txt.en
🚩 Flag
academy{4p0110_1n_7h3_h0us3_d6af8f37}
