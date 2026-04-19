class TextDiff:
    def __init__(self, old_text, new_text):
        self.old_text = old_text.splitlines()
        self.new_text = new_text.splitlines()

    def diff(self):
        old_len = len(self.old_text)
        new_len = len(self.new_text)
        max_len = max(old_len, new_len)
        matrix = [[0] * (new_len + 1) for _ in range(old_len + 1)]
        for i in range(1, old_len + 1):
            matrix[i][0] = i
        for j in range(1, new_len + 1):
            matrix[0][j] = j
        for i in range(1, old_len + 1):
            for j in range(1, new_len + 1):
                if self.old_text[i - 1] == self.new_text[j - 1]:
                    matrix[i][j] = matrix[i - 1][j - 1]
                else:
                    matrix[i][j] = 1 + min(matrix[i - 1][j], matrix[i][j - 1], matrix[i - 1][j - 1])
        return matrix

    def print_diff(self):
        diff_matrix = self.diff()
        old_len = len(self.old_text)
        new_len = len(self.new_text)
        i = old_len
        j = new_len
        while i > 0 or j > 0:
            if i > 0 and j > 0 and self.old_text[i - 1] == self.new_text[j - 1]:
                i -= 1
                j -= 1
            elif i > 0 and j > 0 and diff_matrix[i][j] == diff_matrix[i - 1][j - 1] + 1:
                print(f"- {self.old_text[i - 1]}")
                print(f"+ {self.new_text[j - 1]}")
                i -= 1
                j -= 1
            elif i > 0 and diff_matrix[i][j] == diff_matrix[i - 1][j] + 1:
                print(f"- {self.old_text[i - 1]}")
                i -= 1
            else:
                print(f"+ {self.new_text[j - 1]}")
                j -= 1


old_text = "Bu eski matn.\nUzun metin.\nQisqa metin."
new_text = "Bu yangi matn.\nUzun metin.\nYangi qisqa metin."
text_diff = TextDiff(old_text, new_text)
text_diff.print_diff()