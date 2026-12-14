import csv

PREZZI = {"spada": 10, "scudo": 6, "pozione": 4, "arco": 12, "mantello": 8}


def leggi_vendite(nome_file):
    with open(nome_file,"r",encoding='utf-8') as f:
        reader=csv.DictReader(f)
        vendite=[]
        k=1
        for i in reader:
            k+=1
            if i["quantita"].isdigit():
                raw=(i["avventuriero"],i["oggetto"],int(i["quantita"]))
                vendite.append(raw)
            else:
                print(f"Riga {k} ignorata: quantità non valida '{i["quantita"]}'")
                k-=1
    return vendite


def spesa_per_avventuriero(vendite):
    spesa={}
    for i in vendite:
        spesa[i[0]]=spesa.get(i[0],0) + i[2]*PREZZI[i[1]]
    return spesa


def pezzi_per_oggetto(vendite):
    pezzi={}
    for i in vendite:
        pezzi[i[1]]=pezzi.get(i[1],0) + i[2]
    return pezzi


def clienti_per_oggetto(vendite):
    clienti={}
    for i in vendite:
        clienti[i[1]]=clienti.get(i[1],set())
        clienti[i[1]].add(i[0])
    return clienti


def scrivi_riepilogo(nome_file, spese):
    with open(nome_file,"w") as f:
        for i in spese:
            print(f"{i}: {spese[i]} monete",file=f)


def main():
    vendite = leggi_vendite("Lab07\es3\es3_vendite.csv")
    print("Vendite valide:", len(vendite))

    spese = spesa_per_avventuriero(vendite)
    print("Spesa per avventuriero:")
    for avventuriero in sorted(spese):
        print(f"  {avventuriero:<10} {spese[avventuriero]:>4} monete")

    pezzi = pezzi_per_oggetto(vendite)
    print("Pezzi venduti:")
    for oggetto in sorted(pezzi):
        print(f"  {oggetto:<10} {pezzi[oggetto]:>4}")

    clienti = clienti_per_oggetto(vendite)
    print("Hanno comprato pozioni:", sorted(clienti["pozione"]))

    scrivi_riepilogo("Lab07\es3\es3_riepilogo.txt", spese)
    print("Riepilogo salvato in riepilogo.txt")

main()
