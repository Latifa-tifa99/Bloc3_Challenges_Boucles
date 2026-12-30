nombre = int(input("entre un nombre :"))
n_secret = 37
i = 0
while nombre != n_secret:
    i += 1
    if nombre > n_secret:
        print("trop grand")
    else:
        print("trop petit")
    nombre = int(input("entre un nombre :"))

print(f"Bravo, trouvé en {i} essais")
    

