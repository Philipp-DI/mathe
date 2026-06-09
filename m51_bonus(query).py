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
def cos_similarity(v1, v2): # "Richtung": Kosinusähnlichkeit, Winkel zwischen Vektoren (1 = gleiche Richtung, -1 = entgegengesetzt, 0 = "kein Zusammenhang"")
    dot_prod = dot_product(v1, v2)
    lengths = [vector_length(v)[1] for v in [v1, v2]] # L2-Norm
    if any(length == 0 for length in lengths):
        raise ValueError("Kosinusähnlichkeit ist undefiniert für Nullvektoren. Man kann nicht durch Null teilen.")
    return dot_prod / (lengths[0] * lengths[1])

@same_vector_dimension_check
def get_angle_between_vectors(*vectors) -> float: # "Winkel": Winkel zwischen zwei Vektoren in Grad
    cos_sim = cos_similarity(*vectors)
    angle_rad = m.acos(cos_sim)
    angle_deg = m.degrees(angle_rad)
    return angle_deg

@same_vector_dimension_check
def find_best_match(query, docs_dict: dict):
    best_docs = []
    best_match = -1.1
    for doc_name, vector in docs_dict.items():
        similarity = cos_similarity(query, vector)
        if similarity > best_match:
            best_match = similarity
            best_docs = [doc_name]
        elif similarity == best_match:
            best_docs.append(doc_name)
    return best_docs, best_match

if __name__ == "__main__":
    # Zusatzaufgabe: Suchalgorithmus für Vektoren
    # Mein Szenario: Es liegen Dokumente (Texte) vor. Diese behandeln zum Beipsiel das Thema "Künstliche Intelligenz". Gesucht sind bestimmte Begriffe, dessen Vorkommen durch Vektoren repräsentiert werden. 
    # Definierte Dimensionen (Begriffe): 1."Forschung", 2."Datenschutz", 3."Ethik"
    
    docs = {
        "Dokument 1": [10, 1, 4],
        "Dokument 2": [3, 5, 4],
        "Dokument 3": [3, 5, 4]
    }
    
    query = [1, 1, 1] # Suche nach Artikeln, die alle drei Begriffe in etwa gleicher Häufigkeit behandeln
    vectors = list(docs.values())
    
    best_docs, best_match = find_best_match(query, docs)
    print(f"Die besten Übereinstimmungen für die Anfrage {query} sind '{best_docs}' mit einer Kosinusähnlichkeit von {best_match:.2f}.\n(Hinweis: -1 = keine Ähnlichkeit, 0 = kein Zusammenhang, 1 = identisch)")