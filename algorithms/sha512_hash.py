import hashlib

class SHA512Hash:

    def hash_text(self, plaintext):
        return hashlib.sha512(plaintext.encode()).hexdigest()