import os
import sys
from pathlib import Path


def verarbeite_verzeichnisse(basis_pfad):
    """
    Verarbeitet alle Verzeichnisse im angegebenen Basispfad.

    Args:
        basis_pfad: Pfad zum Hauptverzeichnis mit den Auto-Ordnern
    """
    basis_pfad = Path(basis_pfad)

    if not basis_pfad.exists():
        print(f"❌ Fehler: Pfad '{basis_pfad}' existiert nicht!")
        return

    if not basis_pfad.is_dir():
        print(f"❌ Fehler: '{basis_pfad}' ist kein Verzeichnis!")
        return

    # Statistiken
    verarbeitet = 0
    fertig = 0
    leer = 0
    fehler = 0

    print(f"🔍 Durchsuche Verzeichnisse in: {basis_pfad}\n")

    # Alle Unterverzeichnisse durchgehen
    for eintrag in sorted(basis_pfad.iterdir()):
        if not eintrag.is_dir():
            continue

        # Überspringe Verzeichnisse, die bereits markiert sind
        if "(FERTIG)" in eintrag.name or "(LEER)" in eintrag.name:
            print(f"⏭️  Überspringe bereits markiertes Verzeichnis: {eintrag.name}")
            continue

        try:
            ergebnis = verarbeite_einzelnes_verzeichnis(eintrag)
            verarbeitet += 1

            if ergebnis == "FERTIG":
                fertig += 1
            elif ergebnis == "LEER":
                leer += 1

        except Exception as e:
            print(f"❌ Fehler bei Verzeichnis '{eintrag.name}': {e}")
            fehler += 1

    # Zusammenfassung
    print("\n" + "=" * 60)
    print("📊 ZUSAMMENFASSUNG:")
    print(f"   Verarbeitet: {verarbeitet}")
    print(f"   ✅ Fertig:   {fertig}")
    print(f"   📭 Leer:     {leer}")
    print(f"   ❌ Fehler:   {fehler}")
    print("=" * 60)


def verarbeite_einzelnes_verzeichnis(verzeichnis_pfad):
    """
    Verarbeitet ein einzelnes Verzeichnis.

    Args:
        verzeichnis_pfad: Path-Objekt des zu verarbeitenden Verzeichnisses

    Returns:
        "FERTIG" wenn Meta-Datei > 0 Bytes, "LEER" wenn = 0 Bytes
    """
    verzeichnis_name = verzeichnis_pfad.name

    # Suche nach .meta Dateien im Verzeichnis
    meta_dateien = list(verzeichnis_pfad.glob("*.meta"))

    if not meta_dateien:
        print(f"⚠️  Keine .meta Datei in '{verzeichnis_name}' gefunden")
        return None

    if len(meta_dateien) > 1:
        print(f"⚠️  Mehrere .meta Dateien in '{verzeichnis_name}' gefunden: {[m.name for m in meta_dateien]}")
        # Verwende die erste gefundene

    meta_datei = meta_dateien[0]
    meta_groesse = meta_datei.stat().st_size

    print(f"\n📁 Verzeichnis: {verzeichnis_name}")
    print(f"   Meta-Datei: {meta_datei.name} ({meta_groesse} Bytes)")

    # Entscheide basierend auf Dateigröße
    if meta_groesse > 0:
        # Meta-Datei umbenennen
        neue_meta_name = f"{verzeichnis_name}_handling.meta"
        neue_meta_pfad = meta_datei.parent / neue_meta_name

        if neue_meta_pfad.exists():
            print(f"   ⚠️  Zieldatei existiert bereits: {neue_meta_name}")
        else:
            meta_datei.rename(neue_meta_pfad)
            print(f"   ✏️  Meta-Datei umbenannt: {neue_meta_name}")

        # Verzeichnis umbenennen (FERTIG)
        neuer_verzeichnis_name = f"{verzeichnis_name} (FERTIG)"
        neuer_verzeichnis_pfad = verzeichnis_pfad.parent / neuer_verzeichnis_name

        if neuer_verzeichnis_pfad.exists():
            print(f"   ⚠️  Zielverzeichnis existiert bereits: {neuer_verzeichnis_name}")
        else:
            verzeichnis_pfad.rename(neuer_verzeichnis_pfad)
            print(f"   ✅ Verzeichnis umbenannt: {neuer_verzeichnis_name}")

        return "FERTIG"

    else:  # meta_groesse == 0
        # Meta-Datei NICHT umbenennen
        print(f"   📭 Meta-Datei ist leer (0 Bytes) - wird nicht umbenannt")

        # Verzeichnis umbenennen (LEER)
        neuer_verzeichnis_name = f"{verzeichnis_name} (LEER)"
        neuer_verzeichnis_pfad = verzeichnis_pfad.parent / neuer_verzeichnis_name

        if neuer_verzeichnis_pfad.exists():
            print(f"   ⚠️  Zielverzeichnis existiert bereits: {neuer_verzeichnis_name}")
        else:
            verzeichnis_pfad.rename(neuer_verzeichnis_pfad)
            print(f"   📭 Verzeichnis umbenannt: {neuer_verzeichnis_name}")

        return "LEER"


def main():
    """Hauptfunktion mit Benutzerinteraktion."""
    print("=" * 60)
    print("🚗 Meta-Dateien Umbenennung für Auto-Verzeichnisse")
    print("=" * 60)

    # Pfad abfragen
    if len(sys.argv) > 1:
        basis_pfad = sys.argv[1]
    else:
        basis_pfad = input("\n📂 Bitte Pfad zum Hauptverzeichnis eingeben: ").strip()

        if not basis_pfad:
            print("❌ Kein Pfad angegeben!")
            return

    # Bestätigung einholen
    print(f"\n⚠️  Das Skript wird folgende Aktionen ausführen:")
    print(f"   - Verzeichnisse in: {basis_pfad}")
    print(f"   - Meta-Dateien > 0 Bytes: umbenennen zu 'verzeichnisname_handling.meta'")
    print(f"   - Verzeichnis Suffix bei > 0 Bytes: ' (FERTIG)'")
    print(f"   - Verzeichnis Suffix bei = 0 Bytes: ' (LEER)'")
    print(f"   - Meta-Dateien mit 0 Bytes: NICHT umbenennen")

    antwort = input("\n❓ Fortfahren? (j/n): ").strip().lower()

    if antwort not in ['j', 'ja', 'y', 'yes']:
        print("❌ Abgebrochen.")
        return

    # Verarbeitung starten
    verarbeite_verzeichnisse(basis_pfad)

    print("\n✅ Fertig!")


if __name__ == "__main__":
    main()