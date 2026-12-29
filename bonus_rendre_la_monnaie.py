montant = int(input("Monnaie à rendre : "))

b50 = montant // 50
montant = montant % 50

b20 = montant // 20
montant = montant % 20

p10 = montant // 10
montant = montant % 10

p5 = montant // 5
montant = montant % 5

p2 = montant // 2
montant = montant % 2

p1 = montant

print("Billets de 50 :", b50)
print("Billets de 20 :", b20)
print("Pièces de 10 :", p10)
print("Pièces de 5 :", p5)
print("Pièces de 2 :", p2)
print("Pièces de 1 :", p1)