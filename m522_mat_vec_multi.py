matrix = [(2,2), (3,1)]
vector = [4, 2]

if len(matrix[0]) == len(vector):
    result = []
    for i in range(len(matrix)):
        value = 0
        for j in range(len(vector)):
            value += matrix[i][j] * vector[j]
        result.append(value)
    print(result)