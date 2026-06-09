import math as m
import numpy as np
from functools import wraps

def same_vector_dimension_check(func):
    @wraps(func)
    def wrapper(*vectors, **kwargs):
        if not vectors:
            return None
        len_first = len(vectors[0])
        if not all(len(v) == len_first for v in vectors):
            raise ValueError("Ungleiche Vektorlängen entdeckt! Daten prüfen.")
        return func(*vectors, **kwargs)
    return wrapper

@same_vector_dimension_check
def vector_add(*vectors): # "Gesamtweg": Hypotenuse
    return [sum(values) for values in zip(*vectors)]

@same_vector_dimension_check
def euclidean_distance(*vectors): # "Ähnlichkeit": Abstand zwischen den "Spitzen" der Vektoren
    return m.sqrt(sum((a - b) ** 2 for a, b in zip(*vectors)))

@same_vector_dimension_check
def dot_product(*vectors): # "Ausrichtung": Skalarprodukt, Winkel zwischen Vektoren (positiv = gleiche Richtung, negativ = entgegengesetzt, 0 = orthogonal)
    return sum(a * b for a, b in zip(*vectors))

def vector_scale(v: list, scalar: float | int) -> list: # "Richtung & Geschwindigkeit": Vektor mal Skalar
    return [scalar * a for a in v]

def vector_length(v: list): # Manhattan ("Raster") (L1), Euklidisch ("Luftlinie") (L2)
    l1 = np.linalg.norm(v, ord=1)
    l2 = np.linalg.norm(v, ord=2)
    return l1, l2

@same_vector_dimension_check
def cos_similarity(*vectors): # "Richtung": Kosinusähnlichkeit, Winkel zwischen Vektoren (1 = gleiche Richtung, -1 = entgegengesetzt, 0 = "kein Zusammenhang"")
    dot_prod = dot_product(*vectors)
    lengths = [vector_length(v)[1] for v in vectors] # L2-Norm
    if any(length == 0 for length in lengths):
        raise ValueError("Kosinusähnlichkeit ist undefiniert für Nullvektoren. Man kann nicht durch Null teilen.")
    return dot_prod / (lengths[0] * lengths[1])

@same_vector_dimension_check
def get_angle_between_vectors(*vectors) -> float: # "Winkel": Winkel zwischen zwei Vektoren in Grad
    cos_sim = cos_similarity(*vectors)
    angle_rad = m.acos(cos_sim)
    angle_deg = m.degrees(angle_rad)
    return angle_deg

if __name__ == "__main__":
    VECTORS = {
        "v1": [4, 2],
        "v2": [2, 2],
        "v3": [2.4, 1.20]
    }
    
    all_vectors = list(VECTORS.values())
    
    for key, vector in VECTORS.items():
        l1, l2 = vector_length(vector)
        print(f"Vektor {key} ==> {vector} | L1: {l1:.2f}, L2: {l2:.2f}")
        
    sum_vector = vector_add(*all_vectors)
    print(f"Vektorsumme von {list(VECTORS.keys())} ==> {sum_vector}")
    
    distance = euclidean_distance(VECTORS["v1"], VECTORS["v2"])
    print(f"Euklidische Distanz zwischen {VECTORS['v1']} & {VECTORS['v2']} ==> |{distance:.2f}|")
    
    product = dot_product(VECTORS["v1"], VECTORS["v2"])
    print(f"Skalarprodukt von {VECTORS['v1']} & {VECTORS['v2']} ==> {product}")
    
    cos_sim = cos_similarity(VECTORS["v1"], VECTORS["v2"])
    angle = get_angle_between_vectors(VECTORS["v1"], VECTORS["v2"])
    print(f"Kosinusähnlichkeit zwischen {VECTORS['v1']} & {VECTORS['v2']} ==> {cos_sim:.2f} mit einem Winkel von {angle:.2f}°")