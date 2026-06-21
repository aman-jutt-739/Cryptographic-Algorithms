from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import base64

class DESCipher:

    def encrypt(self, plaintext, key):
        key = key.encode('utf-8')
        cipher = DES.new(key, DES.MODE_ECB)

        ciphertext = cipher.encrypt(pad(plaintext.encode(), DES.block_size))

        return base64.b64encode(ciphertext).decode('utf-8')

    def decrypt(self, ciphertext, key):
        key = key.encode('utf-8')
        ciphertext = base64.b64decode(ciphertext)

        cipher = DES.new(key, DES.MODE_ECB)

        plaintext = unpad(cipher.decrypt(ciphertext), DES.block_size)

        return plaintext.decode('utf-8')