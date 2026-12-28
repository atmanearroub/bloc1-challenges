article = input("saisir votre article : ")
prix = float(input("saisir le prix de l'article : "))
qté = int(input("saisir la quantité : "))
t_Remise = int(input("saisir le taux de la remise en % : "))
total = prix * qté 
remise = total * t_Remise / 100 
payer = total - remise
print(f"article : {article}")
print(f"prix : {prix}")
print(f"quantité : {qté}")
print(f"Remise en % : {t_Remise}")
print(f"{qté} X {article}")
print(f"total : {total : .2f} DH" )
print(f"remise: {remise : .2f} DH")
print(f"à payer : {payer : .2f} DH")
