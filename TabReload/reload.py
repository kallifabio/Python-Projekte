import time
import pygetwindow as gw
import pyautogui
from datetime import datetime


def get_timestamp():
    return datetime.now().strftime("[%d.%m.%Y %H:%M:%S]")


def reload_chrome_tab(title_keyword, interval=10):

    while True:
        # Alle Fenster mit dem Keyword im Titel suchen
        windows = gw.getWindowsWithTitle(title_keyword)

        if not windows:
            print(f"{get_timestamp()} Kein Chrome-Tab mit '{title_keyword}' gefunden.")
        else:
            # Erstes passendes Fenster aktivieren
            window = windows[0]
            window.activate()

            # Kurze Verzögerung, um sicherzustellen, dass das Fenster aktiv ist
            time.sleep(0.5)

            # F5 drücken, um die Seite neu zu laden
            pyautogui.press("f5")
            print(f"{get_timestamp()} Tab '{title_keyword}' wurde neu geladen.")

        # Warten, bevor der nächste Reload passiert
        time.sleep(interval)


# Beispiel: Überwacht und lädt einen Tab mit "YouTube" im Titel alle 10 Sekunden neu
reload_chrome_tab("Flightradar24", interval=1740)
