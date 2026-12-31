entier = 42
flottant = 3.14
texte = "Python"
vrai_ou_faux = True
print(entier, "->", type(entier))
print(flottant, "->", type(flottant))
print(texte, "->", type(texte))
print(vrai_ou_faux, "->", type(vrai_ou_faux))
age_str = input("Quel âge as-tu ?")
print(f"En saisie : {age_str} de type {type(age_str)}")
age_int = int(age_str)
print("Après conversion", age_int, "de type", type(age_int))try:
    age_int = int(input("Quel âge as-tu ?"))

    print(f"Dans 1 ans tu auras {age_int + 1} ans.")
except—
nombre = 10
print(nombre)

nombre = 10 + 5
print(nombre)
liste = [1, 2, 3]
liste.append(4)
age: int = int(input("Age : "))
