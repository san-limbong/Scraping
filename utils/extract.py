import time
import requests
from bs4 import BeautifulSoup
from datetime import datetime

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36"
    )
}

def fetching_content(url):
    try:
        print(f"[DEBUG] Mengambil konten dari: {url}")
        session = requests.Session()
        response = session.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Terjadi kesalahan saat request {url}: {e}")
        return None
    except Exception as e:
        print(f"[ERROR] Unexpected error saat fetching_content: {e}")
        return None

def extract_product_data(product_card, timestamp):
    try:
        title_el = product_card.find('h3', class_='product-title')
        title = title_el.text.strip() if title_el and title_el.text else 'No Title'

        price_el = product_card.find('span', class_='price')
        price = price_el.text.strip() if price_el and price_el.text else 'No Price'

        details = product_card.find_all('p', style=True)
        rating = details[0].text.strip() if len(details) > 0 and details[0].text else 'No Rating'
        colors = details[1].text.strip() if len(details) > 1 and details[1].text else 'No Colors'
        size = details[2].text.strip() if len(details) > 2 and details[2].text else 'No Size'
        gender = details[3].text.strip() if len(details) > 3 and details[3].text else 'No Gender'

        return {
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Colors": colors,
            "Size": size,
            "Gender": gender,
            "Timestamp": timestamp
        }
    except Exception as e:
        print(f"[ERROR] Gagal mengekstrak produk: {e}")
        return None

def scrape_products(base_url, max_pages=50, delay=2):
    try:
        data = []
        extraction_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        for page_number in range(1, max_pages + 1):
            try:
                url = base_url if page_number == 1 else f"{base_url}page{page_number}.html"
                print(f"[INFO] Scraping halaman {page_number}: {url}")

                content = fetching_content(url)
                if not content:
                    print("[WARNING] Konten kosong, menghentikan proses.")
                    break

                soup = BeautifulSoup(content, "html.parser")
                product_cards = soup.find_all('div', class_='collection-card')

                if not product_cards:
                    print("[WARNING] Tidak ada produk di halaman ini, menghentikan proses.")
                    break

                print(f"[DEBUG] Halaman {page_number}: ditemukan {len(product_cards)} produk.")
                for card in product_cards:
                    try:
                        product_data = extract_product_data(card, extraction_time)
                        if product_data:
                            data.append(product_data)
                    except Exception as e_card:
                        print(f"[ERROR] Gagal ekstrak satu kartu produk: {e_card}")
                time.sleep(delay)
            except Exception as e_page:
                print(f"[ERROR] Gagal memproses halaman {page_number}: {e_page}")
                break

        print(f"[DEBUG] Total produk yang di-scrape: {len(data)}")
        return data
    except Exception as e:
        print(f"[ERROR] Gagal scraping secara keseluruhan: {e}")
        return []
