import json
import os

DATA_FILE = "storage/raids.json"


def load_raids():
    if not os.path.exists(DATA_FILE):
        return {}

    if os.path.getsize(DATA_FILE) == 0:
        return {}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}


def save_raids(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def get_raid(message_id: int):
    data = load_raids()
    return data.get(str(message_id))


def create_raid(message_id: int, raid: dict):
    data = load_raids()
    data[str(message_id)] = raid
    save_raids(data)


def update_raid(message_id: int, raid: dict):
    data = load_raids()
    data[str(message_id)] = raid
    save_raids(data)


def delete_raid(message_id: int):
    data = load_raids()

    if str(message_id) in data:
        del data[str(message_id)]
   
    save_raids(data)

def load_data():
    return load_raids()


def save_data(data):
    save_raids(data)