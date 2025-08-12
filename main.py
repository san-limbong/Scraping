import os
from utils.extract import scrape_products
from utils.transform import transform_to_DataFrame, transform_data
from utils.load import store_to_postgre, save_to_csv, store_to_google_sheets

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_URL = 'https://fashion-studio.dicoding.dev/'
DB_URL = 'postgresql+psycopg2://developer:supersecretpassword@localhost:5432/dicodingdb'
CSV_OUTPUT_PATH = os.path.join(BASE_DIR, "products_clean.csv")

SERVICE_ACCOUNT_FILE = os.path.join(BASE_DIR, "client_secret.json")  
SPREADSHEET_ID = '1OSV7BLq3wUNARix1MkgcQnafl2aBGjhqcAxt8nFdC78'  
RANGE_NAME = 'Sheet1!A1'  

def main():
    print("[INFO] Memulai proses scraping...")

    try:
        all_products = scrape_products(BASE_URL, max_pages=50)
    except Exception as e:
        print(f"[ERROR] Terjadi kesalahan saat extract data: {e}")
        all_products = []

    if all_products:
        try:
            df = transform_to_DataFrame(all_products)
            df = transform_data(df)

            save_to_csv(df, CSV_OUTPUT_PATH)
            store_to_google_sheets(df, SPREADSHEET_ID, RANGE_NAME, SERVICE_ACCOUNT_FILE)
            store_to_postgre(df, DB_URL)

            print("[INFO] Proses ETL selesai.")
        except Exception as e:
            print(f"[ERROR] Terjadi kesalahan dalam proses utama: {e}")
    else:
        print("[WARNING] Tidak ada data yang ditemukan.")

if __name__ == "__main__":
    main()
