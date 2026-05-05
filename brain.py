import requests
import json
from agregator import uruchom_agregator
from glos import przeczytaj_na_glos

# WKLEJ TUTAJ NOWY KLUCZ (zastąp ten stary kończący się na 6tY!)
GEMINI_API_KEY = "klucz"

def przygotuj_tekst_dla_ai(wiadomosci_slownik):
    tekst = "Oto dzisiejsze surowe wiadomości zebrane z portali:\n\n"
    for kategoria, newsy in wiadomosci_slownik.items():
        tekst += f"KATEGORIA: {kategoria}\n"
        for news in newsy:
            tekst += f"- {news['tytul']}: {news['opis']}\n"
        tekst += "\n"
    return tekst

def wygeneruj_skrot(tekst_z_agregatora):
    print("Mózg: Analizuję wiadomości i piszę scenariusz...")
    
    # Klasyczny, najbardziej stabilny punkt dostępu
    nazwa_modelu = "gemini-2.5-flash-lite"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{nazwa_modelu}:generateContent?key={GEMINI_API_KEY}"
    
    instrukcja = """
    Jesteś osobistym asystentem informacyjnym. Twój ton jest profesjonalny, naturalny i konwersacyjny, 
    niczym dobry prezenter nowoczesnej stacji radiowej.
    Zrób krótki, płynny skrót najważniejszych informacji.
    Oto dane:
    """
    
    payload = {
        "contents": [{
            "parts": [{"text": instrukcja + tekst_z_agregatora}]
        }]
    }
    
    headers = {'Content-Type': 'application/json'}
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        
        # DIAGNOSTYKA: Jeśli serwer odrzuci zapytanie (kod inny niż 200 OK)
        # to każemy mu wydrukować dokładną wiadomość od inżynierów Google!
        if response.status_code != 200:
            return f"\nOdmowa od serwera Google! Kod błędu: {response.status_code}\nDokładny powód: {response.text}"
        
        dane = response.json()
        gotowy_tekst = dane['candidates'][0]['content']['parts'][0]['text']
        return gotowy_tekst
        
    except Exception as e:
        return f"Wystąpił krytyczny błąd połączenia: {e}"

if __name__ == "__main__":
    zebrane_wiadomosci = uruchom_agregator()
    
    if not zebrane_wiadomosci:
        print("Nie udało się pobrać wiadomości. Sprawdź agregator.")
    else:
        dane_dla_ai = przygotuj_tekst_dla_ai(zebrane_wiadomosci)
        gotowy_skrypt = wygeneruj_skrot(dane_dla_ai)
        
        print("\n" + "="*50)
        print("🎙️ TWÓJ PORANNY SKRÓT INFORMACYJNY 🎙️")
        print("="*50 + "\n")
        print(gotowy_skrypt)
        przeczytaj_na_glos(gotowy_skrypt)