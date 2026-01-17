import random
import json
import os

FISIER_SCORURI = "scoruri.json"

def incarca_scoruri():
    if os.path.exists(FISIER_SCORURI):
        with open(FISIER_SCORURI, "r") as f:
            return json.load(f)
    else:
        return {}


def salveaza_scoruri(scoruri):
    with open(FISIER_SCORURI, "w") as f:
        json.dump(scoruri, f, indent=4)


scoruri_record = incarca_scoruri()


def joaca_joc(nume_jucator):
    print("\nAlege nivelul de dificultate:")
    print("1 - Usor (1-50, 10 incercari)")
    print("2 - Mediu (1-100, 7 incercari)")
    print("3 - Greu (1-200, 5 incercari)")

    nivel = input("Introdu nivelul (1, 2 sau 3): ")

    if nivel == "1":
        maxim = 50
        incercari_maxime = 10
    elif nivel == "2":
        maxim = 100
        incercari_maxime = 7
    else:
        maxim = 200
        incercari_maxime = 5

    numar_secret = random.randint(1, maxim)
    incercari = 0
    scor = 0

    print(f"\nAm ales un numar intre 1 si {maxim}. Ai {incercari_maxime} incercari!")

    while incercari < incercari_maxime:
        ghicire = int(input("Ghiceste numarul: "))
        incercari += 1

        if ghicire == numar_secret:
            print("Felicitari! Ai ghicit numarul!")
            scor = (incercari_maxime - incercari + 1) * 10
            print(f"Scorul tau: {scor} puncte")

            if (
                nume_jucator not in scoruri_record
                or scoruri_record[nume_jucator] < scor
            ):
                scoruri_record[nume_jucator] = scor
                salveaza_scoruri(scoruri_record)

            return scor, incercari

        elif ghicire < numar_secret:
            print("Numarul este mai mare!")
        else:
            print("Numarul este mai mic!")

    print(f"Ai pierdut! Numarul era: {numar_secret}")
    return 0, incercari


def mod_multiplayer():
    print("\nMOD MULTIPLAYER")

    jucator1 = input("Numele primului jucator: ")
    jucator2 = input("Numele celui de-al doilea jucator: ")

    print(f"\n{jucator1} joaca primul!")
    scor1, incercari1 = joaca_joc(jucator1)

    print(f"\n{jucator2} joaca acum!")
    scor2, incercari2 = joaca_joc(jucator2)

    print("\nRezultate finale:")
    print(f"{jucator1}: {scor1} puncte in {incercari1} incercari")
    print(f"{jucator2}: {scor2} puncte in {incercari2} incercari")

    if scor1 > scor2:
        print(f"Castigator: {jucator1}")
    elif scor2 > scor1:
        print(f"Castigator: {jucator2}")
    else:
        print("Egalitate!")


def afiseaza_statistici():
    print("\nSCORURI RECORD:")

    if not scoruri_record:
        print("Nu exista scoruri inca.")
    else:
        for jucator, scor in sorted(
            scoruri_record.items(), key=lambda x: x[1], reverse=True
        ):
            print(f"{jucator}: {scor} puncte")


def meniu_principal():
    while True:
        print("\n=== JOC GHICESTE NUMARUL ===")
        print("1 - Joaca singur")
        print("2 - Joaca multiplayer")
        print("3 - Vezi scoruri record")
        print("4 - Iesire")

        optiune = input("Alege o optiune: ")

        if optiune == "1":
            nume = input("Introdu numele tau: ")
            joaca_joc(nume)
        elif optiune == "2":
            mod_multiplayer()
        elif optiune == "3":
            afiseaza_statistici()
        elif optiune == "4":
            print("La revedere!")
            break
        else:
            print("Optiune invalida!")


if __name__ == "__main__":
    meniu_principal()
