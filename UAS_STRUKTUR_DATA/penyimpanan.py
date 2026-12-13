import json
import os

FILE_DATA = os.path.join(
    os.path.dirname(__file__),
    "data_aplikasi.json"
)

def muat_data():
    """Membaca data dari file JSON. """

    if not os.path.exists(FILE_DATA):
        return {
            "paket": [],
            "pelanggan": []
        }

    try:
        with open(FILE_DATA, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        print("File data tidak dapat dibaca.")
        return {
            "paket": [],
            "pelanggan": []    
        }

def simpan_data(data):
    """Menyimpan data ke file JSON."""

    with open(FILE_DATA, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

