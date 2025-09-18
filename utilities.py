Python
# matriks/utilities.py

def find_determinant(matrix):
    # Hitung determinan matriks
    if matrix.rows != matrix.cols:
        raise ValueError("Matriks harus persegi untuk menghitung determinan.")

    # Basis rekursif
    if matrix.rows == 1:
        return matrix.data[0][0]
    if matrix.rows == 2:
        return matrix.data[0][0]*matrix.data[1][1] - matrix.data[0][1]*matrix.data[1][0]

    det = 0
    for c in range(matrix.cols):
        sub_data = [[row[c] for row in matrix.data[:]] + [row[c+1:] for row in matrix.data[:]]]
        sub_matrix = type(matrix)(sub_data)
        det += ((-1)**c) * matrix.data[0][c] * find_determinant(sub_matrix)
    return det


def is_square(matrix):
    return matrix.rows == matrix.cols


def is_symmetric(matrix):
    if matrix.rows != matrix.cols:
        return False
    for i in range(matrix.rows):
        for j in range(matrix.cols):
            if matrix.data[i][j] != matrix.data[j][i]:
                return False
    return True

def print_matrix(matrix):
    """
    Mencetak isi dari objek matriks.
    """
    for row in matrix.data:
        print(row)
