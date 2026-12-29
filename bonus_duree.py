duree = int(input("Durée en secondes : "))

heures = duree // 3600
reste = duree % 3600

minutes = reste // 60
secondes = reste % 60

print(f"{heures} h {minutes:02d} min {secondes:02d} s")