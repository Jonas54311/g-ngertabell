mult = int(input("säg en siffra "))
mängd = mult * int(input("säg en till siffra "))
for i in range(mängd):
    for k in range(mängd):
        siffra = (i+1)*(k+1)
        print(f"{siffra:3}", end=" ")
    print("")