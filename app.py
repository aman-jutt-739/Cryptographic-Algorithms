import streamlit as st

from algorithms.caesar import CaesarCipher
from algorithms.playfair import PlayfairCipher
from algorithms.aes_cipher import AESCipher
from algorithms.des_cipher import DESCipher
from algorithms.rsa_cipher import RSACipher
from algorithms.ecc_diffie_hellman import ECCDiffieHellman
from algorithms.sha256_hash import SHA256Hash
from algorithms.sha512_hash import SHA512Hash

import time
import pandas as pd

st.set_page_config(
    page_title="Cryptography Security System",
    layout="wide"
)

st.title("🔐 Information Security Cryptography System")

st.sidebar.title("Navigation")

module = st.sidebar.selectbox(
    "Select Module",
    [
        "Home",
        "Classical Cryptography",
        "Symmetric Encryption",
        "Asymmetric Encryption",
        "Hashing",
        "Comparison Dashboard"
    ]
)

# -------------------------------------------------
# HOME PAGE
# -------------------------------------------------

if module == "Home":

    st.header("Project Overview")

    st.write("""
    This project demonstrates various cryptographic techniques including:

    - Classical Cryptography
    - Symmetric Encryption
    - Asymmetric Encryption
    - Elliptic Curve Cryptography
    - Hashing Algorithms

    Built using Python and Streamlit.
    """)

# -------------------------------------------------
# CLASSICAL CRYPTOGRAPHY
# -------------------------------------------------

elif module == "Classical Cryptography":

    st.header("Classical Cryptography")

    algorithm = st.selectbox(
        "Choose Algorithm",
        ["Caesar Cipher", "Playfair Cipher"]
    )

    operation = st.radio(
        "Operation",
        ["Encrypt", "Decrypt"]
    )

    plaintext = st.text_area("Enter Text")

    if algorithm == "Caesar Cipher":

        shift = st.number_input("Shift Value", min_value=1, max_value=25, value=3)

        caesar = CaesarCipher()

        if st.button("Execute Caesar Cipher"):

            start = time.perf_counter()

            if operation == "Encrypt":
                result = caesar.encrypt(plaintext, shift)
            else:
                result = caesar.decrypt(plaintext, shift)

            end = time.perf_counter()

            st.success(result)
            st.info(f"Execution Time: {end - start:.6f} seconds")

    elif algorithm == "Playfair Cipher":

        key = st.text_input("Enter Key")

        playfair = PlayfairCipher()

        if st.button("Execute Playfair Cipher"):

            start = time.perf_counter()

            if operation == "Encrypt":
                result = playfair.encrypt(plaintext, key)
            else:
                result = playfair.decrypt(plaintext, key)

            end = time.perf_counter()

            st.success(result)
            st.info(f"Execution Time: {end - start:.6f} seconds")

# -------------------------------------------------
# SYMMETRIC ENCRYPTION
# -------------------------------------------------

elif module == "Symmetric Encryption":

    st.header("Symmetric Encryption")

    algorithm = st.selectbox(
        "Choose Algorithm",
        ["AES", "DES"]
    )

    operation = st.radio(
        "Operation",
        ["Encrypt", "Decrypt"]
    )

    text = st.text_area("Enter Text")

    if algorithm == "AES":

        key = st.text_input("Enter 16-byte AES Key")
        if len(key) != 16:
            st.warning("Key must be exactly 16 bytes long for AES.")
            # st.stop()
        aes = AESCipher()

        if st.button("Execute AES"):

            start = time.perf_counter()

            if operation == "Encrypt":

                result = aes.encrypt(text, key)

                st.write("IV")
                st.code(result['iv'])

                st.write("Ciphertext")
                st.code(result['ciphertext'])

            else:

                iv = st.text_input("Enter IV")

                result = aes.decrypt(text, key, iv)

                st.success(result)

            end = time.perf_counter()

            st.info(f"Execution Time: {end - start:.6f} seconds")

    elif algorithm == "DES":

        key = st.text_input("Enter 8-byte DES Key")
        if len(key) != 8:
            st.warning("Key must be exactly 8 bytes long for DES.")
            # st.stop()
        des = DESCipher()

        if st.button("Execute DES"):

            start = time.perf_counter()

            if operation == "Encrypt":
                result = des.encrypt(text, key)
            else:
                result = des.decrypt(text, key)

            end = time.perf_counter()

            st.success(result)
            st.info(f"Execution Time: {end - start:.6f} seconds")

# -------------------------------------------------
# ASYMMETRIC ENCRYPTION
# -------------------------------------------------

elif module == "Asymmetric Encryption":

    st.header("Asymmetric Encryption")

    algorithm = st.selectbox(
        "Choose Algorithm",
        ["RSA", "ECC Diffie-Hellman"]
    )

    if algorithm == "RSA":

        rsa = RSACipher()

        if st.button("Generate RSA Keys"):

            private_key, public_key = rsa.generate_keys()

            st.subheader("Public Key")
            st.code(public_key.decode())

            st.subheader("Private Key")
            st.code(private_key.decode())

        text = st.text_area("Enter Text")

        public_key_input = st.text_area("Paste Public Key")
        private_key_input = st.text_area("Paste Private Key")

        operation = st.radio(
            "Operation",
            ["Encrypt", "Decrypt"]
        )

        if st.button("Execute RSA"):

            start = time.perf_counter()

            if operation == "Encrypt":
                result = rsa.encrypt(text, public_key_input)
            else:
                result = rsa.decrypt(text, private_key_input)

            end = time.perf_counter()

            st.success(result)
            st.info(f"Execution Time: {end - start:.6f} seconds")

    elif algorithm == "ECC Diffie-Hellman":

        ecc = ECCDiffieHellman()

        if st.button("Generate Shared Keys"):

            alice_private = ecc.generate_private_key()
            alice_public = ecc.generate_public_key(alice_private)

            bob_private = ecc.generate_private_key()
            bob_public = ecc.generate_public_key(bob_private)

            alice_shared = ecc.derive_shared_key(alice_private, bob_public)
            bob_shared = ecc.derive_shared_key(bob_private, alice_public)

            st.subheader("Alice Shared Key")
            st.code(alice_shared)

            st.subheader("Bob Shared Key")
            st.code(bob_shared)

# -------------------------------------------------
# HASHING
# -------------------------------------------------

elif module == "Hashing":

    st.header("Hashing Algorithms")

    algorithm = st.selectbox(
        "Choose Hashing Algorithm",
        ["SHA-256", "SHA-512"]
    )

    text = st.text_area("Enter Text")

    if st.button("Generate Hash"):

        start = time.perf_counter()

        if algorithm == "SHA-256":
            sha = SHA256Hash()
            result = sha.hash_text(text)

        else:
            sha = SHA512Hash()
            result = sha.hash_text(text)

        end = time.perf_counter()

        st.code(result)
        st.info(f"Execution Time: {end - start:.6f} seconds")

# -------------------------------------------------
# COMPARISON DASHBOARD
# -------------------------------------------------

elif module == "Comparison Dashboard":

    st.header("Algorithm Comparison Dashboard")

    comparison_data = {
        "Algorithm": [
            "Caesar",
            "Playfair",
            "DES",
            "AES",
            "RSA",
            "ECC",
            "SHA-256",
            "SHA-512"
        ],

        "Category": [
            "Classical",
            "Classical",
            "Symmetric",
            "Symmetric",
            "Asymmetric",
            "Asymmetric",
            "Hashing",
            "Hashing"
        ],

        "Security Level": [
            "Very Weak",
            "Weak",
            "Deprecated",
            "Very Strong",
            "Strong",
            "Very Strong",
            "Very Strong",
            "Extremely Strong"
        ],

        "Key Size": [
            "Shift",
            "Keyword",
            "56-bit",
            "128/192/256-bit",
            "2048-bit",
            "256-bit",
            "No Key",
            "No Key"
        ]
    }

    df = pd.DataFrame(comparison_data)

    st.dataframe(df, use_container_width=True)

    st.subheader("Security Strength Overview")

    chart_data = pd.DataFrame(
        {
            'Security Score': [1, 2, 3, 9, 8, 9, 9, 10]
        },
        index=[
            'Caesar',
            'Playfair',
            'DES',
            'AES',
            'RSA',
            'ECC',
            'SHA-256',
            'SHA-512'
        ]
    )

    st.bar_chart(chart_data)