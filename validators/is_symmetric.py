def is_symmetric(matrix):
    # 1. Periksa apakah matriks persegi
    if matrix.rows != matrix.cols:
        return False

    # 2. Periksa elemen (i, j) dengan (j, i)
    for i in range(matrix.rows):
        for j in range(matrix.cols):
            if matrix.data[i][j] != matrix.data[j][i]:
                return False

    # 3. Jika semua sesuai, matriks simetris
    return True
