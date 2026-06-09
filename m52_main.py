import statistics as st
from functools import wraps


def check_matrix(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for matrix in args:
            if isinstance(matrix, list) and all(
                isinstance(row, list) for row in matrix
            ):
                rows = [len(row) for row in matrix]
                expected = st.mode(rows)
                outliers = [
                    (i, length) for i, length in enumerate(rows) if length != expected
                ]
                if outliers:
                    print(
                        f"Datenfehler in Matrix:\n{matrix}\nErwartete Zeilenlänge |{expected}|"
                    )
                    for idx, length in outliers:
                        print(f"Position {idx + 1} hat Länge |{length}|")
                    raise ValueError
        return func(*args, **kwargs)

    return wrapper


@check_matrix
def is_valid_matrix(matrix):
    pass


@check_matrix
def get_shape(*args):
    if not args:
        return (0, 0)
    matrix_shapes = []
    for matrix in args:
        rows = len(matrix)
        cols = len(matrix[0]) if rows > 0 else 0
        # print(f"Valide '{rows}x{cols}-Matrix': {matrix}")
        tuples = (rows, cols)
        matrix_shapes.append(tuples)
    return matrix_shapes


def add_matrices(*args):
    if not args:
        return []
    shapes = get_shape(*args)
    if len(set(shapes)) != 1:  # >1 bedeutet, verschiedene "Formen" (Dimensionen)
        print("Addition aufgrund unterschiedlicher Dimensionen nicht möglich!")
        return []
    result = []
    # print(f"zipped-args: {list(zip(*args))}")
    for rows in zip(*args):  # zip fügt die Reihen der verschiedenen Matrizen zusammen
        # print(list(zip(*rows)))
        result.append(
            [sum(values) for values in zip(*rows)]
        )  # zip führt die Elemente spaltenweise zusammen (1. Element=1. Spalte aller Matrizen, usw.)
    return result


def transpose(matrix) -> list:
    if not matrix:
        return []
    return list(zip(*matrix))


def zipmulti_matrix_vector(matrix, vector):
    is_valid_matrix(matrix)
    if len(matrix[0]) == len(vector):
        result = []
        for rows in matrix:
            value = sum(a * b for a, b in zip(rows, vector))
            result.append(value)
        return result
    else:
        raise ValueError(
            "Spaltenanzahl der Matrix muss mit Vektor-Dimensionen übereinstimmen."
        )


@check_matrix
def zipmulti_matrix_matrix(matrix_a, matrix_b):
    cols_a = len(matrix_a[0])
    rows_b = len(matrix_b)

    if cols_a != rows_b:
        raise ValueError(
            f"Dimensionsfehler: A hat {cols_a} Spalten, B hat {rows_b} Zeilen. Müssen aber gleich sein."
        )

    transposed_b = transpose(matrix_b)
    result = [
        [round(sum(a * b for a, b in zip(row_a, col_b)), 10) for col_b in transposed_b]
        for row_a in matrix_a
    ]
    return result


@check_matrix
def inverse(matrix):
    if len(matrix) != len(matrix[0]):
        raise ValueError("Nur quadratische Matrizen können invertiert werden.")
    n = len(matrix)
    identity_matrix = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    augmented_matrix = [row_m + row_i for row_m, row_i in zip(matrix, identity_matrix)]

    for i in range(n):
        augmented_matrix[i] = [x / augmented_matrix[i][i] for x in augmented_matrix[i]]
        for j in range(n):
            if i != j:
                factor = augmented_matrix[j][i]
                augmented_matrix[j] = [
                    x - factor * y
                    for x, y in zip(augmented_matrix[j], augmented_matrix[i])
                ]

    inverse_matrix = [row[n:] for row in augmented_matrix]
    return inverse_matrix


if __name__ == "__main__":
    matrix_1 = [[7, 7], [7, 7], [7, 7]]
    matrix_2 = [[1, 2], [3, 4], [5, 6]]
    matrix_3 = [[8, 8], [8, 8], [8, 8]]
    matrix_4 = [(4, 7), (2, 6)]
    matrix_5 = [(0.6, -0.7), (-0.2, 0.4)]
    vector = [2, 4]
    print(f"Addition: {add_matrices(matrix_1, matrix_3)}")
    print(f"Matrix-Vector-Produkt: {zipmulti_matrix_vector(matrix_2, vector)}")
    print(f"Matrix-Matrix-Produkt: {zipmulti_matrix_matrix(matrix_4, matrix_5)}")
