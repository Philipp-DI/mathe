def falk_schema(matrix_a, matrix_b):
    rows_a, cols_a = len(matrix_a), len(matrix_a[0])
    rows_b, cols_b = len(matrix_b), len(matrix_b[0])

    if cols_a != rows_b:
        raise ValueError(f"Dimensionsfehler: A hat {cols_a} Spalten, B hat {rows_b} Zeilen.")

    result = []
    for i in range(rows_a):
        row = []
        for j in range(cols_b):
            value = sum(matrix_a[i][k] * matrix_b[k][j] for k in range(cols_a))
            row.append(value)
        result.append(row)

    all_values = [v for row in matrix_a for v in row] + \
                [v for row in matrix_b for v in row] + \
                [v for row in result for v in row]
    w = max(len(str(v)) for v in all_values) + 2

    left_pad = " " * (w * cols_a + 5)

    # B-Spalten vertikal stapeln
    b_rows = rows_b  # Anzahl Zeilen in B = Anzahl Elemente pro Spalte
    for r in range(b_rows):
        print(left_pad, end="")
        for col in range(cols_b):
            print(f"{matrix_b[r][col]:>{w}}", end="")
        print()

    # Trennlinie
    print("-" * (w * cols_a + 8 + w * cols_b))

    # Zeilen A + Ergebnis
    for i in range(rows_a):
        print(f"{str(matrix_a[i]):>{w * cols_a + 3}} |", end="")
        for j in range(cols_b):
            print(f"{result[i][j]:>{w}}", end="")
        print()

    print(f"\nErgebnis ({rows_a}x{cols_b}):")
    for row in result:
        print(f"{row}")

    return result


if __name__ == "__main__":
    A = [(4,7), (2,6)]

    B = [(-3,3.5), (1,-2)]

    falk_schema(A, B)