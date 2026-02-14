import json
import shutil
from datetime import datetime
from pathlib import Path
from json import JSONDecodeError

DATA_FILE = Path("data/phonebook.json")
BACKUP_DIR = Path("data/backups")
BACKUP_DIR.mkdir(parents=True, exist_ok=True)


def json_loader():
    try:
        with DATA_FILE.open('r',encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except JSONDecodeError:
        if DATA_FILE.exists():
            backup_data_file()
            return []



def save_data(contacts, make_backup=False):
    if make_backup:
        backup_data_file()
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(contacts, f, ensure_ascii=False, indent=4)



def backup_data_file():
    if not DATA_FILE.exists():
        print("Файл для резервной копии не найден.")
        return
    backup_name = BACKUP_DIR / f"phonebook{datetime.now().strftime('%Y%m%d%H%M%S')}.json"
    shutil.copy2(DATA_FILE, backup_name)
    print('резервная копия создана успешно')