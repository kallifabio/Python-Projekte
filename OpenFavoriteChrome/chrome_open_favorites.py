#!/usr/bin/env python3
"""
chrome_open_favorites.py
Öffnet alle Chrome‑Lesezeichen, die ein bestimmtes Wort im Titel oder in der URL tragen,
mit 5 Sekunden Verzögerung zwischen den Tabs.
"""

import json
import os
import sys
import time
import webbrowser
from pathlib import Path

# --------------- Einstellungen -----------------
SEARCH_TERM = "IKEA"        # <‑‑ Wort hier anpassen oder via CLI übergeben
DELAY_SECONDS = 3             # Wartezeit zwischen Tabs
# -----------------------------------------------

def default_bookmark_path() -> Path:
    """Ermittelt den Standard‑Speicherort der Chrome‑Bookmarks für das aktuelle OS."""
    home = Path.home()
    if sys.platform.startswith("win"):
        return home / "AppData" / "Local" / "Google" / "Chrome" / "User Data" / "Default" / "Bookmarks"
    elif sys.platform == "darwin":
        return home / "Library" / "Application Support" / "Google" / "Chrome" / "Default" / "Bookmarks"
    else:  # Linux & Co.
        return home / ".config" / "google-chrome" / "Default" / "Bookmarks"

def load_bookmarks(bookmark_file: Path) -> dict:
    try:
        with bookmark_file.open("r", encoding="utf‑8") as f:
            return json.load(f)
    except FileNotFoundError:
        sys.exit(f"[Fehler] Bookmark‑Datei nicht gefunden: {bookmark_file}")
    except json.JSONDecodeError as e:
        sys.exit(f"[Fehler] Konnte JSON nicht lesen: {e}")

def collect_urls(node: dict) -> list[str]:
    """Rekursiv alle URLs aus dem Bookmark‑Baum sammeln."""
    urls = []
    if node.get("type") == "url":
        urls.append({"title": node.get("name", ""), "url": node.get("url", "")})
    for child in node.get("children", []):
        urls.extend(collect_urls(child))
    return urls

def main(search_word: str):
    bookmark_file = default_bookmark_path()
    data = load_bookmarks(bookmark_file)

    # Alle URLs sammeln
    all_urls = []
    roots = data.get("roots", {})
    for root in roots.values():
        all_urls.extend(collect_urls(root))

    # Filtern
    search_lower = search_word.lower()
    matching = [
        entry["url"] for entry in all_urls
        if search_lower in entry["title"].lower() or search_lower in entry["url"].lower()
    ]

    if not matching:
        print(f"Keine Lesezeichen mit '{search_word}' gefunden.")
        return

    print(f"{len(matching)} passende Lesezeichen gefunden – Tabs werden geöffnet …")

    # Tabs öffnen
    for idx, url in enumerate(matching, 1):
        webbrowser.open_new_tab(url)
        print(f"[{idx}/{len(matching)}] Geöffnet: {url}")
        if idx < len(matching):
            time.sleep(DELAY_SECONDS)

if __name__ == "__main__":
    # Optionales Suchwort via Kommandozeile (python script.py "stichwort")
    term = sys.argv[1] if len(sys.argv) > 1 else SEARCH_TERM
    main(term)
