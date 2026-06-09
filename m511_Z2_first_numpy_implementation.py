import numpy as np

# Aus aufg. 2 - 255 weiß, 0 schwarz
a = np.array([255, 0, 255, 0])
print("a:", a)
b = np.array([255, 255, 0, 0])
print("b:", b)

print(f"{a.shape}, {a.dtype}")
print(f"{b.shape}, {b.dtype}")