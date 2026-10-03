import codecs

def solve():
    # Ciphertext provided by the challenge
    ciphertext = "cvpbPGS{r34q1at_u43q_bd1337_71337133}"
    
    # Decode using ROT13
    plaintext = codecs.decode(ciphertext, 'rot_13')
    
    print(f"[+] Decrypted Flag: {plaintext}")

if __name__ == "__main__":
    solve()
