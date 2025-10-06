# Programm, mis tervitab kasutajat ja kuvab tema andmed

# 1. Tervitus
print("Tere, maailm!")

# 2. Küsi kasutaja nimi
nimi = input("Mis on sinu nimi? ")

# 3. Küsi kasutaja vanus
# input() tagastab sõne, seega teisendame selle arvuks (int)
vanus = int(input("Kui vana sa oled? "))

# 4. Kuvame tervituse koos nime ja vanusega
print(f"Tere, maailm! Tervitan sind {nimi}! Sa oled {vanus} aastat vana.")

# --- Lisainfo: muutujate tüübid ---

vanus = 18                  # täisarv (int)
eesnimi = "Jaak"            # sõne (str)
pikkus = 16.5               # komaarv (float)
kas_käib_koolis = True      # tõeväärtus (bool)

# Võimalik ka teine väärtus:
# kas_käib_koolis = False

# Kuvame muutujate tüübid ekraanile
print("\nMuutujate tüübid:")
print("vanus =", vanus, "→", type(vanus))
print("eesnimi =", eesnimi, "→", type(eesnimi))
print("pikkus =", pikkus, "→", type(pikkus))
print("kas_käib_koolis =", kas_käib_koolis, "→", type(kas_käib_koolis))

