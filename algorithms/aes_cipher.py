from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import base64

class AESCipher:

    def encrypt(self, plaintext, key):
        key = key.encode('utf-8')
        cipher = AES.new(key, AES.MODE_CBC)

        ciphertext = cipher.encrypt(pad(plaintext.encode(), AES.block_size))

        return {
            'iv': base64.b64encode(cipher.iv).decode('utf-8'),
            'ciphertext': base64.b64encode(ciphertext).decode('utf-8')
        }

    def decrypt(self, ciphertext, key, iv):
        key = key.encode('utf-8')

        iv = base64.b64decode(iv)
        ciphertext = base64.b64decode(ciphertext)

        cipher = AES.new(key, AES.MODE_CBC, iv)

        plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)

        return plaintext.decode('utf-8')