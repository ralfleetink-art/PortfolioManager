# Portfolio Manager

**Dokument:** Geschäftsprozesse  
**Version:** 1.0

---

# Dokumente

- 00_Vision.md
- 01_Architektur.md
- 02_Datenmodell.md
- **03_Geschaeftsprozesse.md**
- 04_Entscheidungen.md
- 05_Roadmap.md
- 06_Changelog.md

---

# 1. Grundsatz

Der Benutzer arbeitet nicht mit Tabellen, sondern mit Geschäftsprozessen.

Die Anwendung erzeugt daraus die notwendigen Daten.

Zentrale Geschäftsprozesse sind:

- Investieren
- Auszahlen
- Reinvestieren
- Transferieren

Alle Prozesse erzeugen intern Walletbewegungen.

---

# 2. Investieren

## Ziel

Kapital wird in ein neues oder bestehendes Investment investiert.

## Ablauf

1. Produkt auswählen
2. Asset auswählen
3. Neues Investment oder bestehendes Investment erhöhen
4. Betrag erfassen
5. Quellwallet auswählen
6. Buchungsdatum erfassen
7. Bemerkung optional erfassen
8. Investition speichern

## Regeln

- Das Produkt bestimmt die Plattform.
- Das Asset gehört zum Investment.
- Bei einem neuen Investment wird automatisch ein Contract erzeugt.
- Bei einem bestehenden Investment wird dieses erhöht.
- Die Zielwallet ist die Plattform-Wallet der Plattform und des Assets.
- Pro Plattform und Asset gibt es genau eine Plattform-Wallet.

## Automatische Aktionen

Bei neuem Investment:

- Contract erzeugen
- Status zunächst Wartend
- Walletbewegung erzeugen
- Contract auf Aktiv setzen
- Startdatum auf Buchungsdatum setzen

Bei bestehendem Investment:

- Walletbewegung erzeugen
- Contract bleibt Aktiv

---

# 3. Auszahlen

## Ziel

Kapital oder Ertrag wird aus einem Investment ausgezahlt.

## Ablauf

1. Investment auswählen
2. Betrag erfassen
3. Zielwallet auswählen
4. Buchungsdatum erfassen
5. Optional Investment beenden
6. Bemerkung optional erfassen
7. Auszahlung speichern

## Regeln

- Die Quellwallet ist die Plattform-Wallet des Investments.
- Die Zielwallet muss dasselbe Asset besitzen.
- Das Investment ist Pflicht.
- Das Investment kann mit dieser Auszahlung beendet werden.

## Automatische Aktionen

- Walletbewegung erzeugen
- Falls Investment beendet wird:
  - Status auf Beendet setzen
  - Enddatum auf Buchungsdatum setzen

---

# 4. Reinvestieren

## Ziel

Ertrag wird auf derselben Plattform erneut investiert.

## Ablauf

1. Plattform-Wallet bestimmen
2. Asset auswählen
3. Betrag erfassen
4. Bestehendes Investment erhöhen oder neues Investment erzeugen
5. Optional bisheriges Investment beenden
6. Buchungsdatum erfassen
7. Bemerkung optional erfassen
8. Reinvestition speichern

## Regeln

- Quellwallet und Zielwallet sind dieselbe Plattform-Wallet.
- Die Reinvestition bleibt innerhalb derselben Plattform und desselben Assets.
- Der Benutzer entscheidet, ob ein bestehendes Investment erhöht oder ein neues Investment erzeugt wird.
- Bei einem neuen Investment erscheint die Investmentanlage direkt im Prozess.

## Automatische Aktionen

- Walletbewegung erzeugen
- Falls neues Investment:
  - Contract erzeugen
  - Status auf Aktiv setzen
  - Startdatum setzen
- Falls bisheriges Investment beendet wird:
  - Status auf Beendet setzen
  - Enddatum setzen

---

# 5. Transferieren

## Ziel

Assets werden zwischen zwei Nicht-Plattform-Wallets verschoben.

## Ablauf

1. Quellwallet auswählen
2. Zielwallet auswählen
3. Betrag erfassen
4. Buchungsdatum erfassen
5. Bemerkung optional erfassen
6. Transfer speichern

## Regeln

- Es ist kein Investment beteiligt.
- Beide Wallets müssen dasselbe Asset besitzen.
- Plattform-Wallets sind in diesem Prozess nicht vorgesehen.

## Automatische Aktionen

- Walletbewegung erzeugen

---

# 6. Zentrale Regeln

## Plattform-Wallet

Wenn eine Plattform-Wallet beteiligt ist, ist ein Investment erforderlich.

## Investmentstatus

Der Status eines Investments wird nicht manuell gepflegt.

- Wartend: nach technischer Anlage ohne Buchung
- Aktiv: nach erster Investition
- Beendet: nach Auszahlung mit Vertragsende

## Startdatum

Das Startdatum wird durch die erste Investition gesetzt.

## Enddatum

Das Enddatum wird durch eine Auszahlung oder Reinvestition mit Vertragsende gesetzt.

## Beträge

Beträge werden nicht im Investment gespeichert.

Sie werden aus Walletbewegungen berechnet.

---

# 7. Zusammenfassung

Die Geschäftsprozesse bilden die Arbeit des Investors ab.

Der Benutzer beschreibt, was passiert ist.

Die Anwendung erzeugt daraus:

- Walletbewegungen
- Investments
- Statusänderungen
- Startdatum
- Enddatum

Alle Auswertungen entstehen später aus diesen Ereignissen.