import requests
from bs4 import BeautifulSoup

def cek_status_halaman(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, "html.parser")
        judul = soup.title.string.strip() if soup.title else "Tanpa Judul"
        
        print(f"Berhasil terhubung ke: {url}")
        print(f"Judul Halaman: {judul}")
    except requests.exceptions.RequestException as error:
        print(f"Gagal mengakses halaman: {error}")

if __name__ == "__main__":
    target_url = "https://example.com"
    cek_status_halaman(target_url)
