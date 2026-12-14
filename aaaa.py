def insieme(file):
    with open(file,"r",encoding='utf-8') as f:
        s=set()
        for i in f:
            if i!='\n':
                n=i.strip()
                s.add(n)

    print(s)
    return(s)



def main():

    list=["esploratori", "guerrieri", "scassinatori"]
    dict={}
    for nome in list:
        file=f"Lab07/es4/es4_gilda_{nome}.txt"
        dict[nome]=insieme(file)

    for gilda,nome in dict.items():
        print(f"{gilda}: {len(nome)}")

    avventurieri=dict[list[0]].union(dict[list[1]],dict[list[2]])
    print(f"Avventure diverse: {len(avventurieri)}")

    tutte=dict[list[0]].intersection(dict[list[1]],dict[list[2]])
    print(f"In tutte e tre le gilde: {tutte}")

    solo_esploratori=dict[list[0]].difference(dict[list[1]],dict[list[2]])
    solo_guerrieri=dict[list[1]].difference(dict[list[0]],dict[list[2]])
    solo_scassinatori=dict[list[2]].difference(dict[list[1]],dict[list[0]])
    
    print(f"Solo esploratori: {solo_esploratori}")

    solo_uno= solo_esploratori.union(solo_guerrieri).union(solo_scassinatori)
    solo=sorted(solo_uno)
    solo=" ".join(solo)
    print(f"In una sola gilda: {solo}")
    
    elenco={}
    for i in dict:
        for avven in dict[i]:
            elenco[avven]=elenco.get(avven,set())
            elenco[avven].add(i)

    ordine=sorted(elenco)

    with open("Lab07/es4/elenco_gilde.txt","w",encoding='utf_8') as f:
        for i in ordine:
            s=" ".join(elenco[i])
            print(f"{i}: {s}",file=f)

'''   
    esploratori=insieme("Lab07/es4/es4_gilda_esploratori.txt")
    guerrieri=insieme("Lab07/es4/es4_gilda_guerrieri.txt")
    scassinatori=insieme("Lab07/es4/es4_gilda_scassinatori.txt")
    
    with open("Lab07/es4/es4_gilda_{gilda}.txt","r",encoding='utf-8') as f:
        print(f"")
    avventurieri=esploratori.union(guerrieri).union(scassinatori)
    print(len(avventurieri))
'''

main()