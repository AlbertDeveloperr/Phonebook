from ui.menu import show_all_contacts
from core.storage import save_data


def search_contacts(contacts):
    query = input("введите имя/телефон/email для поиска: ").strip().lower()
    if not query:
        print('поиск не может быть пустым')
        return
    con = [c for c in contacts if query in  c.get('name','').lower()  or query in c.get('phone','') or query in c.get('email','').lower()]
    if not con:
        print('ничего не найдено')
        return
    quantity = len(con)
    print(f'найдено {quantity} контактов')
    show_all_contacts(con)




def sort_contacts(contacts):
    query = input('Выберите вариант сортировки: name | date (по умолчанию name): ').strip().lower() or 'name'
    if query == 'data':
        contacts.sort(key = lambda x:x.get('created_at',''))
        show_all_contacts(contacts)
        save_data(contacts,make_backup=True)
        return
    contacts.sort(key = lambda x:x.get('name','').lower())
    show_all_contacts(contacts)
    save_data(contacts, make_backup=True)
