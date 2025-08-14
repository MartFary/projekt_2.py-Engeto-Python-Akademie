
#projekt_2.py: druhý projekt do Engeto Online Python Akademie
#
#author: Martina Farkavcová
#email: martinafarkavcova@gmail.com

import random

def uvitaci_zprava() -> None:
    """Program pozdraví uživatele a vypíše úvodní text."""
    print("Ahoj!")
    print("Vygeneroval jsem pro tebe náhodné 4-místné číslo.")
    print("Pojď si zahrát hru s býky a kravami.")
    print("Zadej číslo:")

def tajne_cislo() -> str:  
    """Program vytvoří tajné 4 místné číslo 
    (číslice musí být unikátní a nesmí začínat 0)."""
    seznam_cisel = list("0123456789")
    cislo = ""

    while True:
        cislo = "".join(random.sample(seznam_cisel, 4))
        if cislo[0] != "0":
            return cislo
        

def validni_cislo_uzivatele(uzivatel: str) -> tuple[bool, str]:
    """Program uživatele upozorní na chybně zadané číslo."""
    if len(uzivatel) != 4:
        return False, "Zadej 4 čísla."
    if not uzivatel.isdigit():
        return False, "Neplatné znaky, zadej pouze čísla."
    if uzivatel[0] == "0":
        return False, "Číslo nesmí začínat nulou."
    if len(set(uzivatel)) != 4:
        return False, "Čísla se nesmí opakovat."
    return True, ""

def vyhodnoceni_tipu_uzivatele(uzivatel: str, tajne: str) -> tuple[int, int]:
    """Porovná tip uživatele s tajným číslem."""
    byci = 0
    kravy = 0
    for pozice, cislice in enumerate(uzivatel):
        if cislice == tajne[pozice]:
            byci += 1
        elif cislice in tajne:
            kravy += 1
    return byci, kravy


def pluralize(count: int, entry: str, singular: str, plural: str) -> str:
    """Ošetření gramatiky při výstupu jednotného či množného čísla:
    count: počet kusů (0-4),
    entry: pro 0 kusů,
    singular: pro 1 kus,
    plural: pro 2-4 kusy."""
    if count == 0:
        return f"{count} {entry}"
    elif count == 1:
        return f"{count} {singular}"
    else:
        return f"{count} {plural}"

def main() -> None:
    """Spustí hlavní herní smyčku."""
    uvitaci_zprava()
    hadane_cislo = tajne_cislo()
    pokus = 0
    max_pokusu = 10

    while True:
        if pokus >= max_pokusu:
            print(f"Vyčerpáno 10 pokusů.")
            print(f"Tajné číslo bylo: {hadane_cislo}.")
            print(f"Zahraj si novou hru.")
            break

        uzivatel = input(">> ")
        validni, error = validni_cislo_uzivatele(uzivatel)

        if not validni:
            print("Chyba:", error)
            continue

        pokus += 1
        byci, kravy = vyhodnoceni_tipu_uzivatele(uzivatel, hadane_cislo)

        print(f"{pluralize(byci, 'býků', 'býk', 'býci')},"
              f"{pluralize(kravy, 'krav', 'kráva', 'krávy')}")

        if byci == 4:
            print(f"Gratuluji k uhodnutí tajného čísla!")
            break


if __name__ == "__main__":
    main()