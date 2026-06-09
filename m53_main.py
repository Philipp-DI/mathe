A = [[2, 5, 1], [3, 6, 4], [6, -9, 1]]
b = [7, 5, 3]

ROMAN_NUMS = [
    (1, "I"),
    (5, "V"),
    (10, "X"),
    (50, "L"),
    (100, "C"),
    (500, "D"),
    (1000, "M"),
]


def num_to_roman(number: int):
    hi_to_lo = list(sorted(ROMAN_NUMS, reverse=True))
    roman_fmt: str = ""
    # Base-func, indexed-enum iteration for demonstrative purpose
    for i, (value, roman_symbol) in enumerate(hi_to_lo):
        fits_in_count = number // value
        roman_fmt += fits_in_count * roman_symbol
        number %= value

        # subtractive form logic, new for-loop makes use of the idx
        for next_value, next_roman_symbol in hi_to_lo[i + 1 :]:
            if (
                next_value >= value
            ):  # skips all higher values in this new iterative loop
                continue
            complement = value - next_value
            if number >= complement and next_value * 2 != value:
                roman_fmt += next_roman_symbol + roman_symbol
                number -= complement
                break

    return roman_fmt


# ---
# Tests und Wiederholung
# print(list((zip(*A))))  # = [(2, 3, 8), (5, 6, 9), (1, 4, 10)]
# print(list(enumerate(zip(A, b))))
#
# print(list((zip(zip(*A), b))))  # =[((2, 3, 8), 7), ((5, 6, 9), 5), ((1, 4, 10), 3)]
# # Matrix-Vektor Multi find: (sum(zip(*Matrix))) * (vec_value @ vector_index @ matrix_index)
#
# print([sum(transposed_rows) for transposed_rows in zip(*A)])
# print("-" * 30)
#
# # My final experimental one-liner for matrix-vector-multiplication:
# print([sum(transposed_rows) * vecval for transposed_rows, vecval in zip(zip(*A), b)])
# # Further practice. sum of all squared elements (flattening):
# print(sum(element**2 for row in A for element in row))

# A = [[2,   5,   1], [ 3,   6,   4], [ 8,   9,  10]]
#       *    *    *     *    *    *     *    *    *
# v = [x_1, x_2, x_3],[x_1, x_2, x_3],[x_1, x_2, x_3]
# ---
# I     : 2x_1 + 5x_2 + x_3 = 7
# II    : 3x_1 + 6x_2 + 4x_3 = 5
# III   : 8x_1 + 9x_2 + 10x_3 = 3
# ---
# b = [     7,              5,              3]

augmented_matrix = list(zip(A, b))
print(f"Augmented Matrix: {augmented_matrix}")


# ---
# Aufgabe
def print_system(A, b):
    # create "copy"
    A = [row[:] for row in A]
    b = b[:]

    variables = [f"'x_{i + 1}'" for i in range(len(b))]
    for i, (row, result) in enumerate(
        zip(A, b)
    ):  # [(i: 0, (row: [2, 5, 1], result: 7)), (1, ([3, 6, 4], 5)), (2, ([8, 9, 10], 3))]
        terms = []
        for j, coeff in enumerate(
            row
        ):  # i=0-cycle -> (j: 0[coeff: 2, coeff: 5, coeff: 1], j: 1[c3,c6,c4], etc.
            sign = " "
            if coeff == 0:
                continue
            elif coeff > 0 and terms:
                sign = "+ "
            elif coeff < 0:
                if j == 0:
                    sign = "-"
                else:
                    sign = "- "

            coeff_str = str(abs(coeff))
            terms.append(f"{sign}{coeff_str}{variables[j]}")

        equation = " ".join(terms) if terms else "0"
        print(f"{num_to_roman(i + 1):<6}: {equation} = {result}")


print_system(A, b)


# ---
# m532_Z1:
def eliminate(A, b):
    rows = len(A)  # cols count
    cols = len(A[0])
    A = [row[:] for row in A]
    b = b[:]

    if len(A) != len(b):
        raise ValueError("Matrix-Zeilenanzahl muss mit Vektorgröße übereinstimmen!")

    for pivot in range(cols):
        if A[pivot][pivot] == 0:  # check for 0
            for k in range(pivot + 1, rows):  # rows below
                if (
                    A[k][pivot] != 0
                ):  # another indirect 0 check, swaps if below is not 0
                    A[pivot], A[k] = A[k], A[pivot]
                    b[pivot], b[k] = b[k], b[pivot]
                    break
                else:
                    continue
        for i in range(pivot + 1, rows):
            factor = A[i][pivot] / A[pivot][pivot]
            for j in range(cols):
                A[i][j] = round(A[i][j] - (factor * A[pivot][j]), 5)
            b[i] = round(b[i] - (factor * b[pivot]), 5)
    for row, b_val in zip(A, b):
        if all(val == 0 for val in row):
            if b_val == 0:
                return A, b, "Unendlich viele Lösungen"
            else:
                return A, b, "Keine Lösung"
    return A, b


eliminated_matrix = eliminate(A, b)
print(f"Eliminierte Matrix: {eliminated_matrix}.")


def det_2x2(matrix_quad_2):
    a, b = matrix_quad_2[0]
    c, d = matrix_quad_2[1]
    det = a * d - b * c
    return det


def det_3x3(matrix_quad_3):
    a, b, c = matrix_quad_3[0]
    d, e, f = matrix_quad_3[1]
    g, h, i = matrix_quad_3[2]
    det = ((a * e * i) + (b * f * g) + (c * d * h)) - (
        (g * e * c) + (h * f * a) + (i * d * b)
    )
    return det


M = [[5, -1, 4], [1, 1, 1], [4, 0, -1]]
print(det_3x3(M))
