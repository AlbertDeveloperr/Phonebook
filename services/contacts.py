from datetime import datetime
from core.validators import normalize_phone, validate_email, validate_phone
from core.utils import next_id, find_contact_by_id
from core.storage import save_data




def add_contact(contacts):
    name = input('имя обязательно: ').strip()
    phone = input('телефон необязательно: ').strip()
    email = input('email необязательно: ').strip()
    note = input('примечание необязательно: ').strip()

    if not name:
        print('имя обязательно')
        return

    if phone and not validate_phone(phone):
        print('телуфон заполнен не карректно')
        return

    for c in contacts:
        if c['name'] == name and normalize_phone(c['phone']) == normalize_phone(phone):
            print('Такой контакт уже существует.')
            return

    if email and not validate_email(email):
        print('email заполнен не карректно')
        return

    new_contact = {
        'id': next_id(contacts),
        'name': name,
        'phone': normalize_phone(phone),
        'email': email,
        'note': note,
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    }

    contacts.append(new_contact)
    save_data(contacts, make_backup=True)
    print("Контакт успешно добавлен!")




def update_contact(contacts):
    c_id = get_id_input()
    c = find_contact_by_id(contacts, c_id)
    if not c:
        print('контакт не найден')
        return

    name = input('имя обязательно: ').strip() or c['name']
    phone = input('телефон необязательно: ').strip() or c.get('phone','')
    email = input('email необязательно: ').strip() or c.get('email','')
    note = input('примечание необязательно: ').strip() or c.get('note','')

    if not validate_phone(phone):
        print("Телефон заполнен некорректно")
        return

    if not validate_email(email):
        print("email заполнен некорректно")
        return

    for c in contacts:
        if c['id'] == c_id:
            continue
        if c['name'] == name and normalize_phone(c['phone']) == normalize_phone(phone):
            print('такой контакт уже сушествует')
            return

    c['name'] = name
    c['phone'] = normalize_phone(phone)
    c['email'] = email
    c['note'] = note
    c['updated_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    save_data(contacts, make_backup=True)


def get_id_input():
    c_id = input('ввадите ID: ').strip()
    if not c_id:
        print('ID не введён')
        return None
    if not c_id.isdigit():
        print('ID должен быть числом')
        return None
    return int(c_id)

def delete_contact(contacts):
    c_id = get_id_input()
    if c_id is None:
        return
    c = find_contact_by_id(contacts,c_id)
    if not c:
        print('контакт не найден')
        return
    contacts.remove(c)
    save_data(contacts,make_backup=True)
    print('контакт удалён успешно')