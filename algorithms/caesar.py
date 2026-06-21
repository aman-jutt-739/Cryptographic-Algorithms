class CaesarCipher:
    def encrypt(self, plaintext, shift):
        result = ""

        for char in plaintext:
            if char.isalpha():
                start = ord('A') if char.isupper() else ord('a')
                result += chr((ord(char) - start + shift) % 26 + start)
            else:
                result += char

        return result

    def decrypt(self, ciphertext, shift):
        return self.encrypt(ciphertext, -shift)