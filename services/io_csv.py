import csv
from datetime import datetime
from core.validators import normalize_phone
from core.utils import next_id
from core.storage import save_data



def export_csv(contacts):
    if not contacts:
        print('Контактная книга пуста. Экспорт невозможен.')
        return
    file_name = input('Введите имя файла для экспорта (по умолчанию phonebook_export.csv): ').strip() or "phonebook_export.csv"
    header = ['id', 'name', 'phone', 'email', 'note', 'created_at', 'updated_at']
    with open(file_name,'w',newline='',encoding='utf-8') as f:
        writer = csv.DictWriter(f,fieldnames=header)
        writer.writeheader()
        writer.writerows(contacts)
    print(f"Экспорт выполнен в файл {file_name}")


def import_csv(contacts):
    file_name = input('Введите имя файла: ').strip()
    if not file_name:
        print('пустой поиск недопустим')
    if not file_name.endswith('.csv'):
        file_name += '.csv'

    try:
        with open(file_name,'r',newline='',encoding='utf-8') as f:
            reader = csv.DictReader(f)
            seen = {(c['name'].lower(),normalize_phone(c.get('phone',''))) for c in contacts}

            added  = 0
            for csv_contact in reader:
                name = csv_contact.get('name').strip()
                if not name:
                    continue
                phone = normalize_phone(csv_contact.get('phone',''))

                key = (name.lower(),phone)
                if key in seen:
                    print(f"Контакт {name} уже существует")
                    continue

                new_contact = {
                    'id':next_id(contacts),
                    'name':csv_contact['name'],
                    'phone':normalize_phone(csv_contact.get('phone','')),
                    'email':csv_contact.get('email',''),
                    'note':csv_contact.get('note',''),
                    'created_at':datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'updated_at':''
                }
                added  += 1
                contacts.append(new_contact)
            save_data(contacts,make_backup=True)
            print(f'добавлено {added} контактов')

    except FileNotFoundError:
        print('ошыбка')
        return
