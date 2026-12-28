monnaie = int(input("saisir la monnaie à rendre : "))
billet50 = monnaie // 50 
rest50 = monnaie % 50 
print(f"billet de 50 : {billet50} ")
billet20 = rest50 // 20 
rest20 = rest50 % 20 
print(f"billet de 20 : {billet20} ")
pi10 = rest20 // 10 
rest10 = rest20 % 10
print(f"pièces de 10 : {pi10} ")
pi5 = rest10 // 5 
rest5 = rest10 % 5
print(f"pièces de 5: {pi5} ")
pi2 = rest5 // 2 
rest2 = rest5 % 2 
print(f"pièces de 2: {pi2} ")
pi1 = rest2 // 1 
print(f"pièces de 1: {pi1} ")
