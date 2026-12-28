import math
x1 = float(input("saisir la coordonée 1 de point x : "))
y1 = float(input("saisir la coordonée 2 de point x : "))
x2 = float(input("saisir la coordonée 1 de point y : "))
y2 = float(input("saisir la coordonée 2 de point y : "))
distance = math.sqrt(((x2 - x1)**2) + ((y2 - y1)**2))
print(f"Distance : {distance : .2f}")