
def show_menu():
    print()
    print("Телефонная книга — доступные действия:")
    print("1. Показать все контакты")
    print("2. Добавить контакт")
    print("3. Обновить контакт (по ID)")
    print("4. Удалить контакт (по ID)")
    print("5. Поиск")
    print("6. Сортировка")
    print("7. Экспорт в CSV")
    print("8. Импорт из CSV")
    print("9. Резервная копия (backup)")
    print("10. Выход")


def show_all_contacts(contacts):
    if not contacts:
        print('Контактная книга пуста')
        return
    header = ['id', 'name', 'phone', 'email', 'note', 'created_at' ]
    print(f"{header[0]:<5} {header[1]:<20} {header[2]:<20} {header[3]:<25} {header[4]:<15} {header[5]}")
    print('_'*110)

    for c in contacts:
        print(f"{c['id']:<5} {c['name']:<20} {c.get('phone',''):<20} {c.get('email',''):<25} {c.get('note',''):<15} {c.get('created_at','')} ")
