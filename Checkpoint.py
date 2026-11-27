# Question 1 – Multiplier tous les éléments d'une liste

liste = [2, 3, 6]

resultat = 1

for nombre in liste:
    resultat *= nombre

print("Résultat :", resultat)

# Question 2 – Trier une liste de tuples selon le dernier élément

liste = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]

liste.sort(key=lambda x: x[-1])

print(liste)

# Question 3 – Combiner deux dictionnaires

d2 = {'a': 300, 'b': 200, 'd': 400}

# Question 4 – Générer un dictionnaire de carrés

n = int(input("Entrez un nombre : "))

dictionnaire = {}

for i in range(1, n + 1):

    dictionnaire[i] = i * i

print(dictionnaire)

# Question 5 – Trier une liste de tuples selon un nombre flottant

liste = [
    ('item1', '12.20'),
    ('item2', '15.10'),
    ('item3', '24.5')
]

liste.sort(key=lambda x: float(x[1]), reverse=True)

print(liste)

# Question 6 – Créer, parcourir, ajouter et supprimer des éléments dans un ensemble (Set)

nombres = {0, 1, 2, 3, 4}

print(nombres)