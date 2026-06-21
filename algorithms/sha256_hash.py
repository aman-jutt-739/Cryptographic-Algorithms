import hashlib

class SHA256Hash:

    def hash_text(self, plaintext):
        return hashlib.sha256(plaintext.encode()).hexdigest()