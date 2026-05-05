import os
from gtts import gTTS
from playsound import playsound

def przeczytaj_na_glos(tekst):
    print("Głośnik: Przygotowuję syntezę mowy...")
    nazwa_pliku = "wiadomosci.mp3"
    
    # 1. Tworzymy plik dźwiękowy z tekstem (lang='pl' to polski lektor Google)
    tts = gTTS(text=tekst, lang='pl', slow=False)
    tts.save(nazwa_pliku)
    
    print("Głośnik: Odtwarzam...")
    
    # 2. Uruchamiamy odtwarzacz wbudowany w Windowsa
    try:
        playsound(nazwa_pliku)
    except Exception as e:
        print(f"Nie udało się odtworzyć dźwięku: {e}")
        
    print("Głośnik: Zakończono czytanie.")

if __name__ == "__main__":
    # Test działania modułu
    probka_tekstu = "Dzień dobry. Moduł głosowy został uruchomiony pomyślnie. Jestem gotowy do czytania wiadomości."
    przeczytaj_na_glos(probka_tekstu)