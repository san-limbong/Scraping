import os
from sqlalchemy import create_engine
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

def store_to_postgre(data, db_url):
    try:
        print(f"[DEBUG] Jumlah baris DataFrame yang akan disimpan: {len(data)}")
        if data is None or getattr(data, "empty", True):
            print("[WARNING] DataFrame kosong. Penyimpanan dibatalkan.")
            return
        engine = create_engine(db_url)
        with engine.connect() as con:
            data.to_sql('productstoscrape', con=con, if_exists='append', index=False)
            print(f"[INFO] {len(data)} baris berhasil ditambahkan ke tabel 'productstoscrape'.")
    except Exception as e:
        print(f"[ERROR] Terjadi kesalahan saat menyimpan data ke PostgreSQL: {e}")

def save_to_csv(data, file_path):
    try:
        if data is None or getattr(data, "empty", True):
            print("[WARNING] DataFrame kosong. Penyimpanan ke CSV dibatalkan.")
            return
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        data.to_csv(file_path, index=False)
        print(f"[INFO] Data berhasil disimpan ke CSV: {file_path}")
    except Exception as e:
        print(f"[ERROR] Gagal menyimpan data ke CSV: {e}")

def store_to_google_sheets(data, spreadsheet_id, range_name, service_account_file):
    try:
        if data is None or getattr(data, "empty", True):
            print("[WARNING] DataFrame kosong. Penyimpanan ke Google Sheets dibatalkan.")
            return

        values = [data.columns.tolist()] + data.values.tolist()

        SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
        creds = Credentials.from_service_account_file(service_account_file, scopes=SCOPES)
        service = build('sheets', 'v4', credentials=creds)
        sheet = service.spreadsheets()

        body = {'values': values}
        sheet.values().update(
            spreadsheetId=spreadsheet_id,
            range=range_name,
            valueInputOption='RAW',
            body=body
        ).execute()

        print(f"[INFO] Data berhasil disimpan ke Google Sheets: {spreadsheet_id}")
    except FileNotFoundError:
        print(f"[ERROR] File service account '{service_account_file}' tidak ditemukan.")
    except Exception as e:
        print(f"[ERROR] Gagal menyimpan data ke Google Sheets: {e}")
