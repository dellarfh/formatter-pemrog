# matriks/utilities/formatter.py
def to_string(matrix):
    """Mengubah matriks menjadi string dengan format baris-kolom."""
    result = []
    for row in matrix.data:
        result.append(" ".join(map(str, row)))
    return "\n".join(result)  # Perbaikan: gunakan join untuk format yang benar

if __name__ == "__main__":
    class DummyMatrix:
        def __init__(self, data):
            self.data = data

    m = DummyMatrix([[1, 2], [3, 4]])
    print("Hasil fungsi to_string:")
    print(to_string(m))
