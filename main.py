# Phonebook
from core.storage import json_loader, backup_data_file
from ui.menu import show_menu, show_all_contacts
from services.contacts import add_contact, update_contact, delete_contact
from services.search import search_contacts, sort_contacts
from services.io_csv import import_csv, export_csv


def main():
    contacts = json_loader()
    while True:
        show_menu()
        op = input("Выберите действие: ").strip()
        if op == '1':
            show_all_contacts(contacts)
        elif op == '2':
            add_contact(contacts)
        elif op == '3':
            update_contact(contacts)
        elif op == '4':
            delete_contact(contacts)
        elif op == '5':
            search_contacts(contacts)
        elif op == '6':
            sort_contacts(contacts)
        elif op == '7':
            export_csv(contacts)
        elif op == '8':
            import_csv(contacts)
        elif op == '9':
            backup_data_file()
        elif op == '10':
            print("Выход. Пока!")
            break
        else:
            print("Неизвестное действие.")

if __name__ == "__main__":
    main()


