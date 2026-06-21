from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64

class RSACipher:

    def generate_keys(self):
        key = RSA.generate(2048)

        private_key = key.export_key()
        public_key = key.publickey().export_key()

        return private_key, public_key

    def encrypt(self, plaintext, public_key):
        key = RSA.import_key(public_key)
        cipher = PKCS1_OAEP.new(key)

        ciphertext = cipher.encrypt(plaintext.encode())

        return base64.b64encode(ciphertext).decode('utf-8')

    def decrypt(self, ciphertext, private_key):
        key = RSA.import_key(private_key)
        cipher = PKCS1_OAEP.new(key)

        ciphertext = base64.b64decode(ciphertext)
        plaintext = cipher.decrypt(ciphertext)

        return plaintext.decode('utf-8')