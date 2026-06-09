def vec_add(v1, v2):
    if len(v1) != len(v2):
        raise ValueError("Vektoren müssen die gleiche Länge haben.")
    return [a + b for a, b in zip(v1, v2)]
    
def vec_scale(v, scalar):
    return [scalar * a for a in v]

if __name__ == "__main__":
    v1 = [100, 0, 0]
    v2 = [0, 50, 0]
    result = vec_add(v1, v2)
    print(result)