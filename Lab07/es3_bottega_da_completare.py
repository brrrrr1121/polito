import csv

# Nel Lab06 i prezzi erano dentro costo_oggetto(), con una catena di if/elif.
# Ora sono in un dizionario: oggetto -> prezzo in monete.
PREZZI = {"spada": 10, "scudo": 6, "pozione": 4, "arco": 12, "mantello": 8}


def leggi_vendite(nome_file):
    # Parametro: nome del file CSV, con una riga di intestazione.
    # Restituisce una lista di tuple (avventuriero, oggetto, quantita),
    # con la quantità convertita in intero.
    # Una riga con quantità non numerica va segnalata con il suo numero
    # (l'intestazione è la riga 1) e ignorata: il programma non si ferma.
    # Usate isdigit() per controllare la quantità prima di convertirla.
    pass


def spesa_per_avventuriero(vendite):
    # Parametro: la lista restituita da leggi_vendite().
    # Restituisce un dizionario avventuriero -> monete spese in totale.
    pass


def pezzi_per_oggetto(vendite):
    # Restituisce un dizionario oggetto -> numero di pezzi venduti.
    pass


def clienti_per_oggetto(vendite):
    # Restituisce un dizionario oggetto -> INSIEME degli avventurieri
    # che lo hanno comprato almeno una volta.
    pass


def scrivi_riepilogo(nome_file, spese):
    # Scrive nel file una riga per avventuriero, in ordine alfabetico:
    # Aragorn: 36 monete
    pass


def main():
    vendite = leggi_vendite("es3_vendite.csv")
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

    scrivi_riepilogo("riepilogo.txt", spese)
    print("Riepilogo salvato in riepilogo.txt")


main()
