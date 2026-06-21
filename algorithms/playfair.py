class PlayfairCipher:

    def generate_matrix(self, key):
        key = key.upper().replace('J', 'I')
        matrix = []
        used = set()

        for char in key:
            if char.isalpha() and char not in used:
                used.add(char)
                matrix.append(char)

        for char in 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
            if char not in used:
                used.add(char)
                matrix.append(char)

        return [matrix[i:i+5] for i in range(0, 25, 5)]

    def find_position(self, matrix, char):
        for row in range(5):
            for col in range(5):
                if matrix[row][col] == char:
                    return row, col

    def prepare_text(self, text):
        text = text.upper().replace('J', 'I')
        text = ''.join(filter(str.isalpha, text))

        prepared = ''
        i = 0

        while i < len(text):
            a = text[i]
            b = ''

            if i + 1 < len(text):
                b = text[i + 1]

            if a == b:
                prepared += a + 'X'
                i += 1
            else:
                prepared += a
                if b:
                    prepared += b
                i += 2

        if len(prepared) % 2 != 0:
            prepared += 'X'

        return prepared
    def decrypt(self, ciphertext, key):
        matrix = self.generate_matrix(key)

        ciphertext = ciphertext.upper().replace('J', 'I')
        ciphertext = ''.join(filter(str.isalpha, ciphertext))

        plaintext = ''

        for i in range(0, len(ciphertext), 2):
            a, b = ciphertext[i], ciphertext[i + 1]

            row1, col1 = self.find_position(matrix, a)
            row2, col2 = self.find_position(matrix, b)

            # Same row
            if row1 == row2:
                plaintext += matrix[row1][(col1 - 1) % 5]
                plaintext += matrix[row2][(col2 - 1) % 5]

            # Same column
            elif col1 == col2:
                plaintext += matrix[(row1 - 1) % 5][col1]
                plaintext += matrix[(row2 - 1) % 5][col2]

            # Rectangle rule
            else:
                plaintext += matrix[row1][col2]
                plaintext += matrix[row2][col1]

        return plaintext
    def encrypt(self, plaintext, key):
        matrix = self.generate_matrix(key)
        plaintext = self.prepare_text(plaintext)

        ciphertext = ''

        for i in range(0, len(plaintext), 2):
            a, b = plaintext[i], plaintext[i + 1]

            row1, col1 = self.find_position(matrix, a)
            row2, col2 = self.find_position(matrix, b)

            # Same row
            if row1 == row2:
                ciphertext += matrix[row1][(col1 + 1) % 5]
                ciphertext += matrix[row2][(col2 + 1) % 5]

            # Same column
            elif col1 == col2:
                ciphertext += matrix[(row1 + 1) % 5][col1]
                ciphertext += matrix[(row2 + 1) % 5][col2]

            # Rectangle rule
            else:
                ciphertext += matrix[row1][col2]
                ciphertext += matrix[row2][col1]

        return ciphertext
    