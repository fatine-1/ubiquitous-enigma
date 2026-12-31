seuil = 10

try:
    note = int(input("Entrez la note de l'étudiant (sur 20) : "))
except ValueError:
    print("Saisie invalide.")
    exit(1)

if note < 0 or note > 20:
    print("Note hors plage.")
elif note >= seuil:
    print("Admis")
else:
    print("Refusé")
  mot_cle = "stop"
message = ""

while message.lower() != mot_cle:
    message = input("Tapez un message (ou 'stop' pour quitter) : ")
    if message.lower() != mot_cle:
        if message.strip != "":
            print(f"Vous avez saisi : {message}")

print("Boucle terminée, mot-clé détecté.")
# 1. Pour afficher les nombres de 1 à 5
for i in range(1, 6):
    print(f"Nombre {i}")

# 2. Exemples de modification d'incrément
# Compter de 2 en 2
for i in range(0, 10, 2):
    print(i)

# Compter à rebours
for i in range(10, 0, -1):
    print(i)
  fruits = ["pomme", "banane", "cerise"]

for index, fruit in enumerate(fruits):
    print(f"{index} -> {fruit}")

# Exemple avec début à 1
for index, fruit in enumerate(fruits, start=1):
    
    print(f"{index} -> {fruit}")
  Seuil =10
notes = []

while True:
    entree = input("Entrez une note ou 'stop' : ").strip()
    if entree.lower() == "stop":
        break

    try:
        note = float(entree)
        notes.append(note)
    except ValueError:
        print("Valeur incorrecte, merci d'entrer un nombre.")

for index, note in enumerate(notes, start=1):
    statut = "Admis" if note >= seuil else "Refusé"
    print(f"Étudiant {index} : Note {note} -> {statut}")
