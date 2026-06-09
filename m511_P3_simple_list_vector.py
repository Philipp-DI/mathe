def create_data_vector(feature_list):
    for x in feature_list:
        if not isinstance(x, (int, float)):
            print(f"Ungültiger Datensatz. Nur int oder float erlaubt. Gefunden: {x} = {type(x)} @index {feature_list.index(x)+1}")
            return "Fehler: Kein Vektor erstellt."
    return feature_list

a = [1, 2, 8, 14, 10]
b = [3, 4]
print(create_data_vector(a + b))