seconde = int(input("saisir un nombre de secondes : "))
nb_heure = seconde // 3600
reste = seconde % 3600
nb_min = reste // 60 
nb_sec = seconde % 60 
print(f"{nb_heure} h {nb_min} min {nb_sec} sec")