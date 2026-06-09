matrix_a = [(4,7), (2,6)]
matrix_b = [(0.6,-0.7), (-0.2,0.4)]
# Zum besseren Verständis:
rows_a, cols_a = len(matrix_a), len(matrix_a[0])
rows_b, cols_b = len(matrix_b), len(matrix_b[0])

result = []
for i in range(rows_a):
    rows = []
    for j in range(cols_b):
        value = 0
        for k in range(cols_a):
            print(f"matrix_a[{i}][{k}] * matrix_b[{k}][{j}] = {matrix_a[i][k]} * {matrix_b[k][j]} = {matrix_a[i][k] * matrix_b[k][j]}")
            value += matrix_a[i][k] * matrix_b[k][j]
        rows.append(round(value, 10))
    print(rows)
    result.append(rows)
print(result)