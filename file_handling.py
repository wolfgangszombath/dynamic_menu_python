def import_data():
    import csv
    options_for_menu = []
    with open('menu.csv', mode='r', encoding='utf-8', newline='') as f:
        reader = csv.reader(f, delimiter=',')
        # Holt die erste Zeile und stoppt

        options_for_menu = next(reader)



    return options_for_menu