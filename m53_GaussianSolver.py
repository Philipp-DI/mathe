A = [[5, -1, 4], [1, 1, 1], [4, 0, -1]]

b = [4, -2, 10]


class GaussianSolver:
    def __init__(self, matrix, vector) -> None:
        if not all(len(m) == len(matrix[0]) for m in matrix) or len(matrix) != len(vector):
            raise ValueError("Matrix fehlerhaft oder Vektorlänge nicht übereinstimmend. Daten prüfen.")
        self.input_matrix = matrix
        self.input_vector = vector
        self.triangular, self.b_mod = self.gaussian_elimination()

    def gaussian_elimination(self):
        ge_matrix = [row[:] for row in self.input_matrix]
        ge_vector = self.input_vector[:]  # constructs shallow copies via slicing

        rows = len(ge_matrix)
        cols = len(ge_matrix[0])  # helps with readability

        if rows != len(ge_vector):
            raise ValueError("Zeilenanzahl der Matrix müssen gleich Vektorlänge sein!")

        for pivot in range(cols):
            """ iterate over every col -> goal: last row=0 in each col except the last """
            if abs(ge_matrix[pivot][pivot]) < 1e-9: # tolerance for floats
                """ if current position is 'already' 0, moves into this loop """
                for i in range(pivot + 1, rows):
                    """ 'starts' at the row below the one containing the 0 (pivot+1) """
                    if ge_matrix[i][pivot] != 0:
                        """ if below is no 0, swaps the entire rows and leaves this loop """
                        ge_matrix[pivot], ge_matrix[i] = ge_matrix[i], ge_matrix[pivot]
                        ge_vector[pivot], ge_vector[i] = ge_vector[i], ge_vector[pivot]
                        break
                    else:
                        """ if there's another 0, continues the loop """
                        continue
            for j in range(pivot + 1, rows):  # 1. run -> j=1, pivot=0
                """ main math loop """
                factor = ge_matrix[j][pivot] / ge_matrix[pivot][pivot]
                # print(f"Faktor: {ge_matrix[j][pivot]} ÷ {ge_matrix[pivot][pivot]}")
                for k in range(pivot, cols):
                    # print(
                    #     f"Schleife: p={pivot}, j={j}, k={k}\n\nRechnung: '{(ge_matrix[j][k])} - {factor} * {ge_matrix[pivot][k]}' \n{ge_matrix[0]}\n{ge_matrix[1]}\n{ge_matrix[2]}\n"
                    # )  # 1. run -> j=0, pivot=0, k=0
                    ge_matrix[j][k] = ge_matrix[j][k] - (factor * ge_matrix[pivot][k])
                    

                ge_vector[j] = ge_vector[j] - (factor * ge_vector[pivot])
        for row, ge_matrix_val in zip(ge_matrix, ge_vector):
            if all(val == 0 for val in row):
                if ge_matrix_val == 0:
                    print("LGS hat unendlich viele Lösungen!")
                    return ge_matrix, ge_vector
                else:
                    print("LGS hat keine Lösung!")
                    return ge_matrix, ge_vector
        triangular_matrix = ge_matrix
        b_mod = ge_vector
        return triangular_matrix, b_mod

    def back_substitution(self):
        t_m_reversed = [row[:] for row in self.triangular][::-1]
        v_b_reversed = self.b_mod[:][::-1]

        rows = len(t_m_reversed)
        cols = len(t_m_reversed[0])
        results = []

        for i in range(rows):
            subtract_me = 0
            for j in range(len(results)):
                subtract_me += results[j] * t_m_reversed[i][cols - j - 1]

            if t_m_reversed[i][cols - i - 1] != 0:
                var_x = (v_b_reversed[i] - subtract_me) / t_m_reversed[i][cols - i - 1]
                results.append(var_x)
            else:
                print("NULL an falscher Stelle entdeckt!")
                x_results = []
                return x_results

        x_results = results[::-1]
        return x_results

    def display(self, matrix, vector) -> str:
        if not matrix or not vector:
            return "No data found."

        # convert everything to strings
        str_matrix = [[str(round(item, 2)) for item in row] for row in matrix]
        str_vector = [str(round(item, 2)) for item in vector]

        # flatten matrix for max width calculation
        max_width_m = max(len(s) for row in str_matrix for s in row)

        # build Matrix rows
        m_rows = []
        for row in str_matrix:
            formatted_row = "  ".join(f"{item:>{max_width_m}}" for item in row)
            m_rows.append(f" [{formatted_row}]")

        # build formatted vector
        formatted_vector = []
        for val in str_vector:
            formatted_vector.append(f"{val:>{max_width_m}}")
        return (
            "Matrix:\n"
            + "\n".join(m_rows)
            + "\nVector:\n"
            + " ["
            + "  ".join(formatted_vector)
            + "]"
        )


testrun = GaussianSolver(A, b)

#print(testrun.gaussian_elimination())

#testrun.back_substitution()
print(testrun.display(testrun.triangular, testrun.b_mod))
