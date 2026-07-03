# Portfolio Manager

**Dokument:** Architektur  
**Version:** 1.0

---

# Dokumente

Dieses Dokument ist Teil der Projektdokumentation.

- 00_Vision.md
- **01_Architektur.md**
- 02_Datenmodell.md
- 03_Geschaeftsprozesse.md
- 04_Entscheidungen.md
- 05_Roadmap.md
- 06_Changelog.md

---

# 1. Ziel der Architektur

Die Architektur des Portfolio Managers verfolgt drei Ziele:

- klare Verantwortlichkeiten,
- einfache Wartbarkeit,
- saubere Trennung zwischen Fachlichkeit, Datenhaltung und Benutzeroberfläche.

Die Anwendung soll mit steigender Funktionalität wachsen können, ohne dass bestehende Komponenten grundlegend verändert werden müssen.

---

# 2. Architekturprinzipien

## Prozesse statt CRUD

Die Anwendung besteht aus zwei Arten von Funktionen.

### Stammdaten

Stammdaten beschreiben die Welt.

Beispiele:

- Assets
- Plattformen
- Partner
- Produkte
- Wallets

Sie werden über CRUD-Services verwaltet.

---

### Geschäftsprozesse

Geschäftsprozesse verändern die Welt.

Beispiele:

- Investieren
- Auszahlen
- Reinvestieren
- Transferieren

Sie bestehen aus mehreren fachlichen Schritten und werden über Use Cases umgesetzt.

---

## Innen präzise – außen intuitiv

Das Datenmodell verwendet fachlich eindeutige Begriffe.

Die Benutzeroberfläche verwendet die Sprache des Investors.

Beispiel:

| Intern | Oberfläche |
|---------|------------|
| Contract | Investment |
| WalletMovement | Investieren |
| Wallet | Wallet |

---

## Single Source of Truth

Jede Information wird genau einmal gespeichert.

Alle weiteren Informationen werden daraus berechnet.

Redundante Daten werden grundsätzlich vermieden.

---

## Ereignisse erzeugen Zustände

Die Anwendung speichert Ereignisse.

Zustände entstehen automatisch.

Beispiele:

- erste Investition → Vertrag wird aktiv
- Vertragsende bei Auszahlung → Vertrag wird beendet
- investiertes Kapital → ergibt sich aus den Buchungen

---

## Realität statt Planung

Die Anwendung speichert ausschließlich tatsächlich ausgeführte Vorgänge.

Geplante Investitionen oder Zielwerte gehören nicht zum Datenmodell.

---

# 3. Schichtenmodell

Die Anwendung besteht aus mehreren klar getrennten Schichten.

```
Streamlit Pages
        │
        ▼
Use Cases
        │
        ▼
CRUD Services
        │
        ▼
SQLAlchemy Modelle
        │
        ▼
SQLite Datenbank
```

Jede Schicht besitzt eine klar definierte Verantwortung.

---

# 4. Projektstruktur

```
database/
    database.py
    models.py

services/
    asset_service.py
    contract_service.py
    product_service.py
    wallet_service.py

use_cases/
    invest.py
    payout.py
    reinvest.py
    transfer.py

pages/
    ...

components/
    ...

docs/
    ...
```

---

# 5. Verantwortlichkeiten

## database

Beschreibt ausschließlich das Datenmodell.

Keine Geschäftslogik.

---

## services

Verwalten genau eine Entität.

Beispiele:

- Product
- Wallet
- Asset
- Contract

Aufgaben:

- lesen
- speichern
- aktualisieren
- löschen

Keine Geschäftslogik.

---

## use_cases

Implementieren komplette Geschäftsprozesse.

Beispiele:

- investieren
- auszahlen
- reinvestieren
- transferieren

Ein Use Case darf mehrere Services verwenden.

Er steuert die komplette Transaktion.

---

## pages

Stellen ausschließlich die Benutzeroberfläche bereit.

Aufgaben:

- Benutzereingaben
- Darstellung
- Aufruf eines Use Cases

Keine Fachlogik.

---

## components

Enthalten wiederverwendbare Oberflächenelemente.

Beispiele:

- Produktkarte
- Investmentkarte
- Walletkarte
- Fortschrittsanzeige

---

# 6. Transaktionen

Geschäftsprozesse bestehen häufig aus mehreren Datenbankoperationen.

Beispiel:

Investieren

- Vertrag anlegen
- WalletMovement erzeugen
- Vertrag aktivieren

Diese Schritte bilden eine gemeinsame Transaktion.

Entweder werden alle Änderungen gespeichert oder keine.

---

# 7. Entwicklungsregeln

Während der Entwicklung gelten folgende Regeln.

## Keine Fachlogik in Streamlit

Die Seiten enthalten ausschließlich Darstellung und Benutzereingaben.

---

## CRUD bleibt CRUD

CRUD-Services enthalten ausschließlich Operationen auf einer einzelnen Entität.

---

## Fachlogik gehört in Use Cases

Geschäftsregeln werden ausschließlich innerhalb eines Use Cases implementiert.

---

## Kleine Sprints

Neue Funktionen werden schrittweise entwickelt.

Jeder Sprint soll lauffähig sein.

---

## Erst verstehen, dann programmieren

Neue Geschäftsprozesse werden zuerst fachlich beschrieben.

Erst danach erfolgt die Implementierung.

---

## Erst zweimal kopieren, dann abstrahieren

Gemeinsame Komponenten entstehen erst dann, wenn sie mehrfach verwendet werden.

---

# 8. Zielbild

Die Anwendung besteht langfristig aus drei Bereichen.

## Konfigurieren

- Assets
- Plattformen
- Partner
- Produkte
- Wallets

---

## Arbeiten

- Investieren
- Auszahlen
- Reinvestieren
- Transferieren

---

## Informieren

- Investments
- Wallets
- Portfolio
- Analysen

---

# 9. Zusammenfassung

Die Architektur trennt konsequent

- Datenhaltung,
- Geschäftslogik,
- Benutzeroberfläche.

Dadurch bleibt die Anwendung einfach erweiterbar und langfristig wartbar.

Die Benutzeroberfläche beschreibt ausschließlich die Arbeitsweise eines Investors.

Die Fachlogik beschreibt ausschließlich die Regeln der Vermögensverwaltung.