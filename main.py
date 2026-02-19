import random

num = 12
nums = [3, 5, 9, 78, 10, 20, 9]

print(nums)
print(nums[0])
print(nums[4])
print(len(nums))
nums.append(15)
nums.sort()
print(nums)
nums.reverse()
print(nums)
nums.insert(2, 30)
print(nums)
nums.remove(9)
print(nums)
nums[3] = 10
print(nums)
print(nums.index(30))
nums[nums.index(10)] = 15
print(nums)

###########

my_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(my_numbers)
print(my_numbers)
for i in my_numbers:
    print(i)

########### 1. Sukurkite ciklą kuris atspausdintų 10 kartų žodį “labas”.

word = "labas"
for i in range (10):
    print("labas")

########### 2. Sukurkite ciklą kuris atspausdintų skaičius nuo 0 iki 9.

for i in range(10):
    print(i)

########### 3. Sukurkite masyvą iš dešimties augalų pavadinimų.

plants = ["roze", "tulpe", "lelija", "slamutis", "gvazdikas", "gebene", "narcizas", "pakalnute", "alyva", "bijunas"]
print(plants)

########### 4. Atspausdinkite kiekvieną 3čio uždavinio augalą atskiroje eilutėje.

print(plants[::3])

########### 5. Atspausdinkite 3čio uždavinio kiekvieną augalą pradedant nuo paskutinio, ir baigiant pirmuoju. (atvirkščias ciklas).

print(plants[::-1])

########### 6. Atspausdinkite kas antrą skaičių nuo 10 iki 50 (porinius)

for i in range(10, 51):
    if i % 2 == 0:
        print(i)

########### 7. Atspausdinkite kas antrą skaičių nuo 10 iki 50.
###########   (porinius) Jei skaičius dalinasi iš 10 be liekanos jo nespausdinkite. ( naudokite continue.) (atspausdinti visus porinus skaičius, išskyrus tuos kurie dalinasi iš 10 be liekanos)

for i in range(10, 51, 2):
    if i % 10 == 0:
        continue
    print(i)

########### 8.Sukurkite ciklą kuris suktųsi nuo 0 iki 20. Suskaičiuokite, kiek kartų kintamasis i turėjo porinę reikšmę;

kiekis = 0

for i in range(21):
    if i % 2 == 0:
        kiekis += 1

print("Porines_reiksmes:", kiekis)

########### 9. Suskaičiuokite kiek 3čio uždavinio masyve yra žodžių trumpesnių nei 5 simboliai, ir kiek ilgesnių nei 7 simboliai. (du skaičiavimai)

print(len(plants))
count = 0
for plant in plants:
    if len(plant) < 5:
        count += 1
        print(plant)
print(count)

print(len(plants))
count = 0
for plant in plants:
    if len(plant) > 7:
        count += 1
        print(plant)
print(count)

########### 10. Suskaičiuokite kiek 3čio uždavinio masyve yra žodžių ilgesnių nei 5 simboliai bet trumpesnių  nei 10 simboliai. (tarp 5 ir 10 simbolių ilgio)

print(len(plants))
count = 0
for plant in plants:
    if len(plant) > 5 and len(plant) < 10:
        count += 1
        print(plant)
print(count)

########### 11.1.Sugeneruokite 300 atsitiktinių skaičių nuo 0 iki 300
###########   2.tspausdinkite juos atskirtus tarpais vienoje eilutėje ir suskaičiuokite kiek tarp jų yra didesnių už 150.
##########  3. Skaičiai didesni nei 275 turi būti atspausdinti skliausteliuose” [ ] “.

skaiciai = []

for i in range(300):
    skaicius = random.randint(0, 300)
    skaiciai.append(skaicius)

print(skaiciai)

for skaicius in skaiciai:
    print(skaicius, end=" ")

for skaicius in skaiciai:
    print(skaicius, end="-")


for skaicius in skaiciai:
    if skaicius > 275:
        print(f"[{skaicius}]", end=" ")
    else:
        print(skaicius, end=" ")

#### Sunkesni 2. Vienoje eilutėje atspausdinkite visus skaičius nuo 1 iki 3000, kurie dalijasi iš 77 be liekanos.
# Skaičius atskirkite kableliais. Po paskutinio skaičiaus kablelio neturi būti.

#for i in range(1, 3001):
    #print(i, end=" ")

skaiciai = []

#for i in range(1, 3001):
    #if i % 77 == 0:
        #print(i, end=" ")

for i in range(1, 3001):
    if i % 77 == 0:
        skaiciai.append(str(i))

print(",".join(skaiciai))

########### Sunkesni 3. Nupieškite kvadratą iš “*”, kurio kraštines sudaro 25“*”.

for i in range(25):
    for j in range(25):
        print("*", end=" ")
    print()



########### Sunkesni 6. Kazys ir Petras žaidžia šaškėm. Petras surenka taškų kiekį nuo 10 iki 20, Kazys surenka taškų kiekį nuo 5 iki 25. Vienoje eilutėje išvesti žaidėjų vardus su taškų kiekiu ir “Partiją laimėjo: laimėtojo vardas”. Taškų kiekį generuokite funkcija random.randint(x,x). Žaidimą laimi tas, kas greičiau surenka 222 taškus. Partijas kartoti tol, kol kažkuris žaidėjas pirmas surenka 222 arba daugiau taškų.




petras_taskai = 0
kazys_taskai = 0
partija = 1

while petras_taskai < 222 and kazys_taskai < 222:
    petras = random.randint(10, 20)
    kazys = random.randint(5, 25)

    petras_taskai += petras
    kazys_taskai += kazys

    if petras > kazys:
        laimetojas = "Petras"
    elif kazys > petras:
        laimetojas = "Kazys"
    else:
        laimetojas = "Lygiosios"

    print(f"{partija} partija: Petras {petras}, Kazys {kazys}. Partiją laimėjo: {laimetojas}")

    partija += 1








