from string import punctuation
from operator import itemgetter

with open("Lab07\\es1\\es1_pergamena.txt", "r", encoding="utf-8") as file:
    volte = {}
    for line in file:

        parole_list = line.split()

        for parola in parole_list:
            parola=parola.strip(punctuation).lower()
            if len(parola) >= 4 :
                volte[parola]=volte.get(parola,0)+1

ordine=sorted(volte.items(), key=itemgetter(1), reverse=True)


print("Lw 5 parole piu frequanti:")
for i in range(5):
    print(f"{ordine[i][0]:>10}:{ordine[i][1]}")

frequenza=sorted(volte.items())

with open("Lab07\\es2\\es2_frequanza.txt","w",encoding='utf-8') as f:
    for i in frequenza:
        print(f"{i[0]}:{i[1]}\n",file = f)
    print(f"Parole diverse:{len(ordine)}",file = f)