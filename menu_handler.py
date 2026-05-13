def show_menu(list):
    start = 65 # ASCII Code von A wird ermittelt
    for item in list:
        if start == 64 + len(list):
            start = 88
        output = "- " + chr(start) + " - " + item
        print(output)
        start += 1

    choice = input("Treffen Sie ihre Auswahl:").upper()
    return choice


def menu_actions(menu_choice):
    import sys
    match menu_choice:
        case "A":print("Anzeigen")
        case "B":print("Filtern")
        case "C":print("Löschen")
        case "X":sys.exit("Programm wird beendet")
        case _: print("Falsche Auswahl")