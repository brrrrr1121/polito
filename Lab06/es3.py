
import random

def danno(attacco, difesa):
    dado = random.randint(1, 6)
    return max(1, attacco + dado - difesa), dado


def attacca(p1, p2):
    energia_prima = p2["energia"]
    danno_subito, dado = danno(p1["attacco"], p2["difesa"])
    p2["energia"] = max(0, energia_prima - danno_subito)

    print(f"{p1['nome']} attacca {p2['nome']}")
    print(f"Attacco {p1['attacco']}, dado {dado}, difesa {p2['difesa']}: danno {danno_subito}")
    print(f"Energia: {energia_prima} -> {p2['energia']}")

    return p2["energia"] > 0


def incontro(p1, p2):
    i = 1

    while True:
        print(f"\nRound {i}")

        if not attacca(p1, p2):
            print(f"Vince {p1['nome']}")
            return p1["nome"]

        if not attacca(p2, p1):
            print(f"Vince {p2['nome']}")
            return p2["nome"]

        i += 1


def main():
    A = {"nome": "Aldrin", "energia": 12, "attacco": 5, "difesa": 3}
    B = {"nome": "Luthiel", "energia": 12, "attacco": 4, "difesa": 3}

    vittorie = {"Aldrin": 0, "Luthiel": 0}

    for p1, p2 in [(A, B), (B, A)]:
        A["energia"] = 12
        B["energia"] = 12

        vincitore = incontro(p1, p2)
        vittorie[vincitore] += 1

    print("\nVittorie Aldrin:", vittorie["Aldrin"])
    print("Vittorie Luthiel:", vittorie["Luthiel"])


main()
