import math as m
from functools import wraps

def same_vector_length_check(func):
    @wraps(func)
    def wrapper(v1, v2, *args, **kwargs):
        if len(v1) != len(v2):
            raise ValueError("Ungleiche Vektorlängen. Dimensionen checken!")
        return func(v1, v2, *args, **kwargs)
    return wrapper
    
@same_vector_length_check
def euclidean_distance(v1, v2):
    return m.sqrt(sum((a - b) ** 2 for a, b in zip(v1, v2)))

@same_vector_length_check
def dot_product(v1, v2):
    return sum(a * b for a, b in zip(v1, v2))

if __name__ == "__main__":
    v1 = [10, 20, 5]
    v2 = [5, 5, 5]
    distance = euclidean_distance(v1, v2)
    print(f"Die euklidische Distanz zwischen {v1} und {v2} beträgt: {distance:.2f}")
    product = dot_product(v1, v2)
    print(f"Das Skalarprodukt zwischen {v1} und {v2} beträgt: {product}")