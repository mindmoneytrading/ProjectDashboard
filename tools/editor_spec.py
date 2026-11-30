"""Feldliste des Bearbeiten-Menüs. Erzeugt das statische HTML des Dialogs und die JS-Konfiguration.

Jedes Feld: (element_id, Notion-Eigenschaft, Spalte im Dashboard-Datensatz, Art, Beschriftung, Optionen/Extras)
Art: text | area | select | date | number | multi | relation
"""
ENT = ["MMT UG", "Persönliche Marke", "Side-Projects"]
TYPES = {
  "aufgabe": dict(title="Aufgabe", new="Neue Aufgabe", dataset="aufgaben", ds="e7c61ee2-5e31-4a18-9fee-64fbf2c36764",
    archive=True, progress=("a-fortschritt", "Letzter Fortschritt"), fields=[
    ("a-name", "Name", "name", "text", "Titel", dict(required=True, wide=True)),
    ("a-status", "Status", "status", "select", "Status", dict(options=["Offen", "In Arbeit", "Blockiert", "Erledigt", "Geparkt"], default="Offen", nonempty=True)),
    ("a-prio", "Priorität", "prio", "select", "Priorität", dict(options=["MUSS", "SOLL", "KANN"])),
    ("a-deadline", "Deadline", "deadline", "date", "Deadline", {}),
    ("a-entitaet", "Entität", "entitaet", "select", "Entität", dict(options=ENT)),
    ("a-projekt", "Projekt-Verknuepfung", "projekt_urls", "relation", "Projekt", dict(wide=True)),
    ("a-projekttext", "Projekt", "projekt", "text", "Projekt-Kürzel (Text)", {}),
    ("a-wirkung", "Wirkung", "wirkung", "multi", "Wirkung", dict(options=["Umsatz", "Reichweite", "Betrieb"])),
    ("a-next", "Nächster Schritt", "naechster_schritt", "area", "Nächster Schritt", dict(wide=True)),
    ("a-fertig", "Fertigkriterium", "fertig", "area", "Fertigkriterium", dict(wide=True)),
  ]),
  "projekt": dict(title="Projekt", new="Neues Projekt", dataset="projekte", ds="5da8040d-bbd2-47b1-9eec-c39d3acca8d0",
    archive=True, progress=("p-fortschritt", "Letzter Fortschritt"), fields=[
    ("p-name", "Name", "name", "text", "Name", dict(required=True, wide=True)),
    ("p-status", "Status", "status", "select", "Status", dict(options=["Geplant", "Aktiv", "Blockiert", "Abgeschlossen", "Geparkt"], default="Geplant", nonempty=True)),
    ("p-prio", "Priorität", "prio", "select", "Priorität", dict(options=["MUSS", "SOLL", "KANN"])),
    ("p-bereich", "Bereich", "bereich", "select", "Bereich", dict(options=["00 Steuerung", "10 MMT UG", "20 Persönliche Marke", "30 Content Gem / SaaS", "40 Social Media", "90 Side-Projects"])),
    ("p-entitaet", "Entität", "entitaet", "select", "Entität", dict(options=ENT)),
    ("p-deadline", "Deadline", "deadline", "date", "Deadline", {}),
    ("p-ziel", "Zielbeitrag", "ziel", "multi", "Zielbeitrag", dict(options=["Umsatz", "Reichweite", "Produkt", "Betrieb"])),
    ("p-meilenstein", "Nächster Meilenstein", "meilenstein", "area", "Nächster Meilenstein", dict(wide=True)),
    ("p-blocker", "Blocker", "blocker", "area", "Blocker / Stand", dict(wide=True)),
  ]),
  "content": dict(title="Beitrag", new="Neuer Beitrag", dataset="content", ds="3526a97b-fc76-474e-be72-88a52cc8de41",
    archive=False, progress=None, fields=[
    ("c-name", "Name", "name", "text", "Titel", dict(required=True, wide=True)),
    ("c-status", "Status", "status", "select", "Status", dict(options=["Idee", "In Produktion", "Geplant", "Veröffentlicht", "Geparkt"], default="Idee", nonempty=True)),
    ("c-prio", "Priorität", "prio", "select", "Priorität", dict(options=["MUSS", "SOLL", "OPTIONAL"])),
    ("c-datum", "Veröffentlichung", "datum", "date", "Veröffentlichung", {}),
    ("c-format", "Format", "format", "select", "Format", dict(options=["Longform", "Short/Reel", "Carousel", "Post", "Artikel"])),
    ("c-ziel", "Ziel", "ziel", "select", "Ziel", dict(options=["Reichweite", "Leads", "Verkauf"])),
    ("c-entitaet", "Entität", "entitaet", "select", "Entität", dict(options=["MMT UG", "Persönliche Marke"])),
    ("c-aufrufe", "Aufrufe", "aufrufe", "number", "Aufrufe", {}),
    ("c-kanal", "Kanal", "kanal", "multi", "Kanal", dict(options=["YouTube", "Instagram", "LinkedIn", "Community", "Newsletter", "Blog", "X"], wide=True)),
    ("c-next", "Nächster Schritt", "naechster_schritt", "area", "Nächster Schritt", dict(wide=True)),
    ("c-cta", "CTA", "cta", "area", "Call to Action", dict(wide=True)),
  ]),
  "kennzahl": dict(title="Kennzahlen-Woche", new="Neue Kennzahlen-Woche", dataset="kennzahlen", ds="bf970300-8cec-401b-93e3-58a6dbe1e316",
    archive=False, progress=None, fields=[
    ("k-zeitraum", "Zeitraum", "zeitraum", "text", "Zeitraum", dict(required=True, wide=True)),
    ("k-stichtag", "Stichtag", "stichtag", "date", "Stichtag (Montag)", {}),
    ("k-datenstatus", "Datenstatus", "datenstatus", "select", "Datenstatus", dict(options=["Ungeprueft", "Teilweise geprueft", "Geprueft"], labels=["ungeprüft", "teilweise geprüft", "geprüft"])),
    ("k-erfasst", "Erfasst durch", "erfasst_durch", "select", "Erfasst durch", dict(options=["Chris", "ChatGPT", "Claude", "Import"])),
    ("k-umsatz-gebucht", "Umsatz gebucht EUR", "umsatz_gebucht", "number", "Umsatz gebucht (€)", {}),
    ("k-umsatz-real", "Umsatz realisiert EUR", "umsatz_realisiert", "number", "Umsatz realisiert (€)", {}),
    ("k-coach-anfr", "Coaching Anfragen", "coaching_anfragen", "number", "Coaching-Anfragen", {}),
    ("k-coach-buch", "Coaching Buchungen", "coaching_buchungen", "number", "Coaching-Buchungen", {}),
    ("k-gespraeche", "Verkaufsgespraeche", "gespraeche", "number", "Verkaufsgespräche", {}),
    ("k-leads", "Neue Leads", "leads", "number", "Neue Leads", {}),
    ("k-klicks", "Angebots Klicks", "angebots_klicks", "number", "Angebots-Klicks", {}),
    ("k-tds-buch", "TDS Buchungen", "tds_buchungen", "number", "TDS-Buchungen", {}),
    ("k-tds-frei", "TDS Freiplaetze", "tds_freiplaetze", "number", "TDS-Freiplätze", {}),
    ("k-web-reg", "Webinar Registrierungen", "webinar_reg", "number", "Webinar-Registrierungen", {}),
    ("k-web-teil", "Webinar Teilnahmen", "webinar_teilnahmen", "number", "Webinar-Teilnahmen", {}),
    ("k-community", "Neue Community Mitglieder", "community_neu", "number", "Neue Community-Mitglieder", {}),
    ("k-newsletter", "Newsletter Anmeldungen", "newsletter", "number", "Newsletter-Anmeldungen", {}),
    ("k-assets", "Content Assets", "content_assets", "number", "Content-Assets", {}),
    ("k-posts", "Posts", "posts", "number", "Posts", {}),
    ("k-views", "Video Views", "video_views", "number", "Video-Views", {}),
    ("k-muss-done", "Abgeschlossene MUSS", "abgeschlossene_muss", "number", "Abgeschlossene MUSS", {}),
    ("k-muss-late", "Ueberfaellige MUSS", "ueberfaellige_muss", "number", "Überfällige MUSS", {}),
    ("k-notiz", "Notiz", "notiz", "area", "Notiz", dict(wide=True, rows=5)),
    ("k-quelle", "Quelle", "quelle", "area", "Quelle", dict(wide=True)),
  ]),
  "routine": dict(title="Routine", new="Neue Routine", dataset="routinen", ds="9bb7dfe0-0820-4de2-bed2-471a4b77f927",
    archive=False, progress=None, fields=[
    ("r-name", "Name", "name", "text", "Name", dict(required=True, wide=True)),
    ("r-status", "Status", "status", "select", "Status", dict(options=["Geplant", "Läuft", "Pausiert"], default="Geplant", nonempty=True)),
    ("r-rhythmus", "Rhythmus", "rhythmus", "select", "Rhythmus", dict(options=["Täglich", "Wöchentlich", "14-tägig", "Monatlich", "Bedarfsweise"])),
    ("r-letzte", "Letzte Durchführung", "letzte", "date", "Letzte Durchführung", {}),
    ("r-naechste", "Nächste Durchführung", "naechste", "date", "Nächste Durchführung", {}),
    ("r-aktion", "Nächste Aktion", "naechste_aktion", "area", "Nächste Aktion", dict(wide=True)),
    ("r-mass", "Ergebnismaß", "ergebnismass", "area", "Ergebnismaß", dict(wide=True)),
  ]),
}

# Kopfbereich des Menüs: Zusammenfassung („Worum geht es“) und Schnellaktionen je Typ.
# brief: (Schlüssel, Beschriftung). Sonderschlüssel: faellig (Termin mit Überfällig-Hinweis), fortschritt, offene (Aufgabenstand).
# quick: (Aktion, Beschriftung). Aktion: status:<Wert> | deadline:<Tage>|none | datenstatus:<Wert>
HEAD = {
  "aufgabe": dict(
    hint="Diese Aufgabe ist überfällig. Erledige sie, setze eine neue Deadline, pausiere sie oder lösche sie.",
    brief=[("faellig", "Termin"), ("fertig", "Fertig, wenn"), ("naechster_schritt", "Nächster Schritt"),
           ("projekt", "Projekt"), ("prio", "Priorität"), ("fortschritt", "Letzter Fortschritt")],
    quick=[("status:Erledigt", "Erledigt"), ("status:In Arbeit", "In Arbeit"), ("status:Blockiert", "Blockiert"),
           ("status:Geparkt", "Pausieren (parken)"), ("status:Offen", "Wieder öffnen"),
           ("deadline:1", "Deadline morgen"), ("deadline:7", "Deadline in 7 Tagen"), ("deadline:none", "Deadline entfernen")],
    note="Pausieren setzt den Status auf „Geparkt“: Die Aufgabe zählt dann nicht mehr als offen oder überfällig und steht im Register Aufgaben unter „Geparkte Aufgaben“. Archivieren blendet sie ganz aus, Löschen verschiebt sie in den Notion-Papierkorb (beides unten im Menü)."),
  "projekt": dict(
    hint="Die Deadline dieses Projekts ist überschritten. Setze eine neue, schließe das Projekt ab oder pausiere es.",
    brief=[("faellig", "Deadline"), ("meilenstein", "Nächster Meilenstein"), ("blocker", "Blocker / Stand"),
           ("offene", "Aufgaben"), ("fortschritt", "Letzter Fortschritt")],
    quick=[("status:Aktiv", "Aktiv"), ("status:Blockiert", "Blockiert"), ("status:Geparkt", "Pausieren (parken)"),
           ("status:Abgeschlossen", "Abschließen"), ("deadline:7", "Deadline in 7 Tagen"), ("deadline:none", "Deadline entfernen")],
    note="Pausieren setzt den Status auf „Geparkt“: Das Projekt zählt nicht mehr als aktiv und steht unter „Abgeschlossene und geparkte Projekte“. Archivieren blendet es ganz aus, Löschen verschiebt es in den Notion-Papierkorb."),
  "content": dict(
    hint="",
    brief=[("datum", "Veröffentlichung"), ("kanal", "Kanal"), ("naechster_schritt", "Nächster Schritt"), ("cta", "Call to Action")],
    quick=[("status:In Produktion", "In Produktion"), ("status:Geplant", "Geplant"), ("status:Veröffentlicht", "Veröffentlicht"),
           ("status:Geparkt", "Parken"), ("status:Idee", "Zurück zu Idee")],
    note="Parken nimmt den Beitrag aus Redaktionsplan und Zeitleiste. Löschen verschiebt ihn in den Notion-Papierkorb."),
  "routine": dict(
    hint="",
    brief=[("rhythmus", "Rhythmus"), ("naechste", "Nächste Durchführung"), ("naechste_aktion", "Nächste Aktion"), ("ergebnismass", "Ergebnismaß")],
    quick=[("status:Läuft", "Läuft"), ("status:Pausiert", "Pausieren"), ("status:Geplant", "Geplant")],
    note="Pausieren hält die Routine an, ohne sie zu löschen."),
  "kennzahl": dict(
    hint="",
    brief=[("datenstatus", "Datenstatus"), ("erfasst_durch", "Erfasst durch"), ("quelle", "Quelle")],
    quick=[("datenstatus:Teilweise geprueft", "Als teilweise geprüft markieren"), ("datenstatus:Geprueft", "Als geprüft markieren")],
    note="Trage nur belegte Werte ein. Ein leeres Feld heißt unbekannt, 0 heißt geprüft null. Setze danach Quelle und Datenstatus."),
}
