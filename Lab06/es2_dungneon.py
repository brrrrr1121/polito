def sconto(n):
    if n >= 8:
        return 15
    elif n >= 4:
        return 10
    else:
        return 0

def costo (oggetto):
    if oggetto == "spada":
        return 10
    if oggetto == "scudo":
            return 6
    if oggetto == "pozione":
            return 5

def tot_i(list):
    somma = 0
    for oggetto in list:
          somma+= costo(oggetto)
    return somma

def tot(list):
    totale=tot_i(list)*(100-sconto(len(list)))/100
    return totale

def quota(list,n):
    return tot(list)/n

def main(list,n):
    for oggetto in list:
        print(f"{oggetto}:{costo(oggetto)} monete")

    print(f"Totale:{tot(list)} monete")
    print(f"A testa:{quota(list,n)} monete")


print ("Compagnia del monello")
main(["spada", "scudo", "pozione", "spada"], 4)
print("Secondo acquisto")
main(["scudo", "pozione"], 2)