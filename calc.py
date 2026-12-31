try:
    num1 = float(input("Entrez le premier nombre : "))
    num2 = float(input("Entrez le deuxième nombre : "))
    operation = input("Choisissez l'opération (+, -, *, /) : ")

    if operation == '+':
        resultat = num1 + num2
    elif operation == '-':
        resultat = num1 - num2
    elif operation == '*':
        resultat = num1 * num2
    elif operation == '/':
        if num2 == 0:
            print("Erreur : Division par zéro impossible.")
            resultat = None
        else:
            resultat = num1 / num2
    else:
        print("Opération invalide.")
        resultat = None

    if resultat is not None:
        print(f"{num1} {operation} {num2} = {resultat}")

except ValueError:
    print("Erreur : Veuillez entrer des nombres valides.")
