from file_handling import import_data
from menu_handler import show_menu, menu_actions

def main():
        menu_actions(show_menu(import_data()))

if __name__ == '__main__':
    main()
