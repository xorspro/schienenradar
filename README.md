# Schienenradar

**Live-Karte, Verspätungen und Engpässe im deutschen Schienennetz.**

Eine einzelne HTML-Datei, die alles mitbringt: Karte mit OpenStreetMap-Hintergrund, Züge als Icons mit
Kennzeichen für Echtzeit oder Fahrplan, Suche nach Bahnhof, Linie oder Zugnummer, Verspätungsübersicht
und eine Engpassanalyse auf Basis des Sollfahrplans. Kein Server, kein Schlüssel, kein Konto:
Doppelklick auf `index.html` genügt.

## Was die Seite kann

- **Karte:** Streckennetz, eingefärbt nach Zügen pro Stunde und Gleis, Züge pro Tag und Gleis oder
  Anteil Fernverkehr. Bahnhöfe mit Abfahrten pro Tag, Spitzenstunde und gleichzeitig stehenden Zügen.
- **Live-Modus:** Züge im aktuellen Kartenausschnitt, laufend aktualisiert, standardmäßig aktiv. Jedes Icon trägt ein
  Kennzeichen: grün **LIVE** (Echtzeitdaten vorhanden) oder grau **OFFLINE** (Position nur nach Fahrplan).
- **Suche:** Bahnhof, Linie oder Zugnummer wie „ICE 597“. Der Treffer zeigt den Zielbahnhof, ein Klick
  öffnet den Fahrtverlauf mit allen Halten, Soll- und Ist-Zeiten.
- **Bahnhof:** Ein Klick auf einen Bahnhof öffnet die Abfahrtstafel der nächsten Stunden, nach Gleis
  sortiert, mit Ziel, Zugnummer und Verspätung. Ein Tipp auf einen Zug zeigt dessen Fahrtverlauf.
  Die Tafel nutzt die Live-Schnittstelle; ohne sie bleibt der Sollfahrplan des Referenztags.
- **Filter:** Über „Filter" lässt sich die Anzeige einschränken: Gattungen, nur Züge mit Echtzeit, nur
  verspätete Züge (ab 5 min), eine Obergrenze für die Anzahl im Ausschnitt und die Darstellung als
  kleine Punkte oder Symbole. Die Anzahl der Züge im Ausschnitt steht im Filter und in der Live-Anzeige.
- **Folgemodus:** Die Karte bleibt auf dem gewählten Zug, bis man selbst zoomt oder verschiebt.
- **Verspätung:** Tagesdurchschnitt, Anteile pünktlich / ab 5 / ab 15 Minuten, Verteilung, Verlauf je
  Stunde, Durchschnitt nach Gattung und die Liste der aktuell am stärksten verspäteten Züge.
- **Warum es eng wird:** Engpassanalyse mit Zahlen zu Gleismangel, Mischverkehr und Knoten.
- **Sollfahrplan:** Zeitleiste mit Wiedergabe für den Referenztag.
- **Hell/Dunkel**, Zugkategorien als Icons (ICE, IC, EN, TGV, FEX, RE, RB, S), weiche Kamerafahrten,
  Leuchtspuren hinter fahrenden Zügen.

## Starten

- **Ohne Server:** `schienenradar-offline.html` im Browser öffnen (Doppelklick). Diese Datei enthält
  die Daten eingebettet. Die Live-Daten kommen aus dem Internet; ohne Verbindung zeigt die Seite den
  Sollfahrplan des Referenztags.
- **Mit Server:** `index.html` ist die schlanke Online-Variante (rund 110 kB) und lädt die Daten aus
  `src/data.json` mit Fortschrittsanzeige nach. Dafür genügt ein beliebiger statischer Webserver,
  zum Beispiel `python3 -m http.server` im Repo-Ordner.
- **GitHub Pages:** `index.html` liegt im Repo-Root. Pages mit dem Branch `main` und dem Ordner `/`
  aktivieren, fertig.

## Datengrundlage

| Quelle | Verwendung | Lizenz |
| --- | --- | --- |
| [gtfs.de](https://gtfs.de) (DELFI e.V.) | Sollfahrplan, Referenztag Dienstag, 12. Januar 2027 | CC BY 4.0 |
| DB InfraGO, INSPIRE-WFS | Streckennetz, Gleiszahl, Höchstgeschwindigkeit | CC BY 4.0 |
| [Transitous](https://transitous.org) (MOTIS) | Live-Positionen, Fahrtverläufe, Abfahrten | offene Schnittstelle, ohne Schlüssel |
| OpenStreetMap (Kacheln) | Hintergrundkarte | © OpenStreetMap-Mitwirkende, ODbL |

Die Namensnennung steht zusätzlich unten rechts in der Seite.

## Wie gerechnet wird

- **Engpässe:** Aus dem Sollfahrplan werden je Streckenabschnitt die Züge pro Stunde und Gleis in der
  Spitzenstunde bestimmt. Ein Engpass ist ein Abschnitt mit mindestens 20 Zügen pro Stunde und Gleis.
  Das ist eine strukturelle Aussage über den Fahrplan, keine tagesaktuelle Betriebslage.
- **Verspätung:** Stichprobe von 10 Minuten je Stunde seit Mitternacht, je Zug wird die maximale
  Ankunftsverspätung an deutschen Zielhalten gezählt. Die Werte werden je Stunde im Browser
  zwischengespeichert (`localStorage`).

## Grenzen

- Viele deutsche Fernzüge melden bei der Live-Quelle keine Echtzeit und stehen daher auf **OFFLINE**.
- Die Verspätungswerte sind eine Stichprobe, keine vollständige Tagesstatistik.
- Die Zielbahnhof-Ermittlung beim Tippen deckt etwa 18 Stunden ab; Züge außerhalb dieses Fensters
  zeigen „Ziel nicht ermittelt“. Beim Klick oder mit Enter wird weiter gesucht.
- Kacheln und Live-Schnittstelle sind für den Privatgebrauch freigegeben. Bei starkem öffentlichem
  Traffic können die Betreiber Anfragen begrenzen. Die Seite hat eine Ausweichkette für Kacheln und
  den Schalter „Karte“.

## Aufbau des Repos

    index.html                 fertige Seite für den Betrieb am Webserver (lädt die Daten nach)
    schienenradar-offline.html fertige Seite mit eingebetteten Daten (Doppelklick, 10,5 MB)
    src/template.html          Quelle der Seite
    src/data.json              aufbereitete Daten (10,4 MB), werden von index.html abgerufen
    scripts/build_page.py      baut beide HTML-Dateien aus src/
    LICENSE                    MIT

Neu bauen:

    python3 scripts/build_page.py

Die Skripte, die aus den Rohdaten (GTFS und Streckennetz) `src/data.json` erzeugen, sind nicht Teil
dieses Repos.

## Lizenz

Der Code steht unter der [MIT-Lizenz](LICENSE). Die Daten unterliegen den Lizenzen der jeweiligen
Quellen (siehe oben). Dieses Projekt ist kein offizielles Angebot der Deutschen Bahn oder eines
Verkehrsverbunds.
