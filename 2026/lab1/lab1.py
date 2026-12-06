# LAB 1: Password Security and Hash Functions
import hashlib
import os
import binascii

def display_hash_info(algorithm_name, plaintext, hash_obj):
    """
    Helper function to display the hash output format and length.
    """
    hash_hex = hash_obj.hexdigest()
    bit_length = len(hash_hex) * 4 # Each hex character represents 4 bits
    
    print(f"--- {algorithm_name} ---")
    print(f"Plaintext : {plaintext}")
    print(f"Hash (Hex): {hash_hex}")
    print(f"Length    : {len(hash_hex)} characters ({bit_length}-bit)")
    print("-" * 40)


def step1_basic_hashing():
    """
    Demonstrate hashing a password using MD5, SHA-1, and SHA-256.
    """
    print("\n[STEP 1: Basic Hash Generation]")
    password = "SuperSecretPassword123"
    
    # Passwords must be encoded to bytes before hashing
    password_bytes = password.encode('utf-8')

    # 1. MD5
    md5_hash = hashlib.md5(password_bytes)
    display_hash_info("MD5", password, md5_hash)

    # 2. SHA-1
    sha1_hash = hashlib.sha1(password_bytes)
    display_hash_info("SHA-1", password, sha1_hash)

    # 3. SHA-256
    sha256_hash = hashlib.sha256(password_bytes)
    display_hash_info("SHA-256", password, sha256_hash)


def step2_avalanche_effect():
    """
    Demonstrate the Avalanche Effect by changing a single character.
    """
    print("\n[STEP 2: The Avalanche Effect]")
    password_1 = "password123"
    password_2 = "Password123" # Only changed lowercase 'p' to uppercase 'P'

    hash_1 = hashlib.sha256(password_1.encode()).hexdigest()
    hash_2 = hashlib.sha256(password_2.encode()).hexdigest()

    print(f"Input 1: '{password_1}'")
    print(f"Hash 1 : {hash_1}\n")
    
    print(f"Input 2: '{password_2}'")
    print(f"Hash 2 : {hash_2}\n")
    
    print("Observation: Despite only a 1-character difference in the plaintext,")
    print("the resulting hashes are completely different.")
    print("-" * 40)


def step3_password_salting():
    """
    Demonstrate how a Salt changes the hash output for identical passwords.
    """
    print("\n[STEP 3: Password Salting]")
    common_password = "iloveyou"

    # Two users have the same password. If unsalted, their hashes will match.
    hash_user1_unsalted = hashlib.sha256(common_password.encode()).hexdigest()
    hash_user2_unsalted = hashlib.sha256(common_password.encode()).hexdigest()
    
    print("UNSALTED (Vulnerable to Rainbow Tables):")
    print(f"User 1 Hash: {hash_user1_unsalted}")
    print(f"User 2 Hash: {hash_user2_unsalted}")
    print("Match? : ", hash_user1_unsalted == hash_user2_unsalted, "\n")

    # Now, let's add unique salts to each user.
    # os.urandom generates cryptographically secure random bytes
    salt_user1 = binascii.hexlify(os.urandom(16)).decode()
    salt_user2 = binascii.hexlify(os.urandom(16)).decode()

    # Concatenate the salt and the password before hashing
    salted_pass_1 = salt_user1 + common_password
    salted_pass_2 = salt_user2 + common_password

    hash_user1_salted = hashlib.sha256(salted_pass_1.encode()).hexdigest()
    hash_user2_salted = hashlib.sha256(salted_pass_2.encode()).hexdigest()

    print("SALTED (Secure):")
    print(f"User 1 Salt: {salt_user1}")
    print(f"User 1 Hash: {hash_user1_salted}\n")
    
    print(f"User 2 Salt: {salt_user2}")
    print(f"User 2 Hash: {hash_user2_salted}\n")
    print("Match? : ", hash_user1_salted == hash_user2_salted)
    print("-" * 40)


if __name__ == "__main__":
    print("=========================================")
    print(" LAB 1: Password Security Demonstration")
    print("=========================================")
    
    step1_basic_hashing()
    step2_avalanche_effect()
    step3_password_salting()
    
    print("\nLab Complete.")
