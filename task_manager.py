from typing import List, Dict


def pridat_ukol(ukoly: List[Dict[str, str]]) -> None:
    """
    Přidá nový úkol do seznamu úkolů.

    Args:
        ukoly: Seznam uložených úkolů.
    """

    while True:

        nazev_ukolu = input(
            "Zadejte název úkolu: "
        ).strip()

        if not nazev_ukolu:
            print(
                "\nNázev úkolu nemůže být prázdný.\n"
            )
            continue

        existujici_ukol = any(
            ukol["nazev"].lower() ==
            nazev_ukolu.lower()
            for ukol in ukoly
        )

        if existujici_ukol:
            print(
                "\nTento úkol již existuje. "
                "Zadejte jiný název úkolu.\n"
            )
            continue

        popis_ukolu = input(
            "Zadejte popis úkolu: "
        ).strip()

        if not popis_ukolu:
            print(
                "\nPopis úkolu nemůže být prázdný.\n"
            )
            continue

        ukol = {
            "nazev": nazev_ukolu,
            "popis": popis_ukolu
        }

        ukoly.append(ukol)

        print(
            f"\nÚkol '{nazev_ukolu}' byl přidán.\n"
        )

        break


def zobrazit_ukoly(
    ukoly: List[Dict[str, str]]
) -> None:
    """
    Zobrazí všechny uložené úkoly.

    Args:
        ukoly: Seznam uložených úkolů.
    """

    if not ukoly:
        print("Seznam úkolů je prázdný.\n")
        return

    print("Seznam úkolů:")

    for index, ukol in enumerate(
        ukoly,
        start=1
    ):
        print(
            f"{index}. "
            f"{ukol['nazev']} - "
            f"{ukol['popis']}"
        )

    print()


def odstranit_ukol(
    ukoly: List[Dict[str, str]]
) -> None:
    """
    Odstraní úkol ze seznamu.

    Args:
        ukoly: Seznam uložených úkolů.
    """

    if not ukoly:
        print("Seznam úkolů je prázdný.\n")
        return

    zobrazit_ukoly(ukoly)

    while True:

        try:

            cislo_ukolu = input(
                "Zadejte číslo úkolu, "
                "který chcete odstranit: "
            ).strip()

            if not cislo_ukolu:
                print(
                    "\nZadání nemůže být prázdné.\n"
                )
                continue

            cislo_ukolu = int(cislo_ukolu)

            if (
                1 <= cislo_ukolu <= len(ukoly)
            ):

                odstraneny_ukol = ukoly.pop(
                    cislo_ukolu - 1
                )

                print(
                    f"\nÚkol "
                    f"'{odstraneny_ukol['nazev']}' "
                    f"byl odstraněn.\n"
                )

                break

            else:
                print(
                    "\nNeplatné číslo úkolu.\n"
                )

        except ValueError:
            print(
                "\nProsím zadejte platné číslo.\n"
            )


def hlavni_menu() -> None:
    """
    Zobrazí hlavní menu aplikace.
    """

    ukoly: List[Dict[str, str]] = []

    while True:

        print("Správce úkolů")
        print("1. Přidat úkol")
        print("2. Zobrazit úkoly")
        print("3. Odstranit úkol")
        print("4. Konec programu")

        volba = input(
            "Vyberte možnost (1-4): "
        )

        print()

        if volba == "1":
            pridat_ukol(ukoly)

        elif volba == "2":
            zobrazit_ukoly(ukoly)

        elif volba == "3":
            odstranit_ukol(ukoly)

        elif volba == "4":
            print("Program ukončen.")
            break

        else:
            print(
                "Neplatná volba. "
                "Zadejte číslo 1-4.\n"
            )


if __name__ == "__main__":
    hlavni_menu()