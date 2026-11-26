import os
import threading

import certifi

# Certyfikaty SSL potrzebne na Androidzie
os.environ.setdefault("SSL_CERT_FILE", certifi.where())

import requests
from kivy.app import App
from kivy.clock import Clock, mainthread
from kivy.core.window import Window
from kivy.lang import Builder

URL = "https://szdw.kielce.com.pl/MBZf7haSwH3k8XGcqRbn6Y/api_meteo/"
STATION_INDEX = 15
REFRESH_SECONDS = 60

KV = """
BoxLayout:
    orientation: "vertical"
    padding: dp(16)
    spacing: dp(8)

    Label:
        text: "STACJA POGODOWA - SZDW KIELCE"
        font_size: "20sp"
        bold: True
        size_hint_y: None
        height: dp(36)

    Label:
        text: "RZECZYCA MOKRA"
        font_size: "16sp"
        size_hint_y: None
        height: dp(28)

    Label:
        id: temp
        text: "--"
        font_size: "64sp"
        bold: True

    Label:
        id: details
        text: "Ładowanie..."
        font_size: "18sp"
        halign: "center"
        valign: "middle"
        text_size: self.size

    Label:
        id: status
        text: ""
        font_size: "13sp"
        color: 0.7, 0.7, 0.7, 1
        size_hint_y: None
        height: dp(40)
        halign: "center"
        text_size: self.size

    Button:
        text: "Odśwież teraz"
        size_hint_y: None
        height: dp(52)
        on_release: app.odswiez()
"""


class PogodaApp(App):
    title = "Pogoda SZDW Kielce"

    def build(self):
        Window.clearcolor = (0.08, 0.1, 0.14, 1)
        self.root_widget = Builder.load_string(KV)
        return self.root_widget

    def on_start(self):
        self.odswiez()
        Clock.schedule_interval(lambda dt: self.odswiez(), REFRESH_SECONDS)

    def odswiez(self):
        self.root_widget.ids.status.text = "Pobieranie danych..."
        threading.Thread(target=self._pobierz, daemon=True).start()

    def _pobierz(self):
        try:
            r = requests.get(URL, timeout=15)
            r.raise_for_status()
            stations = r.json()
            station = next(s for s in stations if s.get("index") == STATION_INDEX)
            w = station["weatherData"]
            if not w:
                self._pokaz_blad("Brak aktualnych pomiarów!")
                return
            self._pokaz(w)
        except Exception as e:
            self._pokaz_blad(f"BŁĄD: {e}")

    @mainthread
    def _pokaz(self, w):
        ids = self.root_widget.ids
        ids.temp.text = f"{w['temp']} °C"
        ids.details.text = (
            f"Odczuwalna: {w['sTemp']} °C\n"
            f"Wilgotność: {w['hum']} %\n"
            f"Prędkość wiatru: {w['wind']['s']}\n"
            f"Kierunek wiatru: {w['wind']['deg']}°"
        )
        ids.status.text = (
            f"Data pomiaru: {w['time']}\n"
            f"Odświeżanie co {REFRESH_SECONDS} s"
        )

    @mainthread
    def _pokaz_blad(self, tekst):
        self.root_widget.ids.status.text = tekst


if __name__ == "__main__":
    PogodaApp().run()
