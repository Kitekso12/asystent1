import feedparser
import requests
from bs4 import BeautifulSoup

# Funkcja do usuwania "śmieci" (tagów HTML) z opisów
def czysc_html(surowy_tekst):
    if not surowy_tekst:
        return "Brak opisu"
    # BeautifulSoup wyciąga sam czysty tekst, ignorując tagi takie jak <p>, <a>, <img>
    czysty_tekst = BeautifulSoup(surowy_tekst, "html.parser").get_text(separator=" ", strip=True)
    return czysty_tekst

def pobierz_newsy(kategoria, url):
    # Tworzymy listę, która będzie zbierać nasze wiadomości dla modelu AI
    wiadomosci_kategorii = []
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        feed = feedparser.parse(response.content)
        
        if not feed.entries:
            return []
        
        # Zbieramy 3 najnowsze nagłówki
        for i in range(min(3, len(feed.entries))):
            artykul = feed.entries[i]
            tytul = artykul.title
            surowy_opis = artykul.description if 'description' in artykul else ""
            
            # Czyścimy opis!
            czysty_opis = czysc_html(surowy_opis)
            
            # Zapisujemy jako słownik
            wiadomosci_kategorii.append({
                "tytul": tytul,
                "opis": czysty_opis
            })
            
    except Exception as e:
        print(f"Błąd z {kategoria}: {e}")
        
    return wiadomosci_kategorii

zrodla = {
    "Świat": "https://rss.nytimes.com/services/xml/rss/nyt/World.xml",
    "Gospodarka": "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=10000664",
    "Polska": "https://www.rmf24.pl/feed"
}

# Główna funkcja, która zbiera wszystko do "paczki"
def uruchom_agregator():
    wszystkie_wiadomosci = {}
    print("Agent: Zbieram poranne wiadomości ze świata...")
    for kategoria, adres_url in zrodla.items():
        wszystkie_wiadomosci[kategoria] = pobierz_newsy(kategoria, adres_url)
    
    print("Agent: Wiadomości zebrane pomyślnie!\n")
    # Kod do testowania - drukuje wynik
    for kategoria, newsy in wszystkie_wiadomosci.items():
        print(f"--- {kategoria.upper()} ---")
        for news in newsy:
            print(f"Tytuł: {news['tytul']}")
            print(f"Zajawka: {news['opis'][:100]}...\n")
            
    return wszystkie_wiadomosci

if __name__ == "__main__":
    uruchom_agregator()