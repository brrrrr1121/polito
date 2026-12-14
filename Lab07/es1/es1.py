from string import punctuation

with open("Lab07\es1\es1_pergamena.txt", "r", encoding="utf-8") as file:
    r=0
    n=0
    parole = []
    for line in file:
        r+=1
        parole_list = line.split()

        for parola in parole_list:
            parola=parola.strip(punctuation).lower()
            parole.append(parola)
    
    print(f"Ci sono {r} righe, {len(parole)} parole")

insieme = set(parole)

almeno_9=[]

for parole in insieme:
    if len(parole) >= 9:
        almeno_9.append(parole)

almeno_9.sort()

print(f"Parole di almeno 9 lettere:{almeno_9}")