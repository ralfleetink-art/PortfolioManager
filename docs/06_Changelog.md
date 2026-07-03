# Portfolio Manager

**Dokument:** Changelog  
**Version:** 1.0

---

# Dokumente

- 00_Vision.md
- 01_Architektur.md
- 02_Datenmodell.md
- 03_Geschaeftsprozesse.md
- 04_Entscheidungen.md
- 05_Roadmap.md
- **06_Changelog.md**

---

# Zweck

Das Changelog dokumentiert die fachliche und technische Entwicklung des Portfolio Managers.

Es beschreibt ausschließlich Änderungen am Projekt und ergänzt die Versionsverwaltung.

---

# Version 1.0

## Architektur

- Projektvision definiert
- Mehrschichtige Architektur eingeführt
- Trennung zwischen Datenmodell, Services, Use Cases und Benutzeroberfläche festgelegt
- Dokumentationsstruktur eingeführt

---

## Datenmodell

### Neu

- Asset
- Plattform
- Partner
- Produkt
- Wallet
- Contract
- WalletMovement

### Entscheidungen

- WalletMovement ist die zentrale Bewegungsentität.
- ContractMovement entfällt.
- Eine Plattform-Wallet existiert je Plattform und Asset.
- Das Asset gehört zum Investment und zur Wallet, nicht zum Produkt.
- Alle Bestände werden aus Walletbewegungen berechnet.

---

## Geschäftsprozesse

Definiert wurden:

- Investieren
- Auszahlen
- Reinvestieren
- Transferieren

Alle Prozesse basieren auf Walletbewegungen.

---

## Benutzeroberfläche

Festgelegt wurde:

- Prozesse statt CRUD
- Investment statt Vertrag
- Assistenten statt Eingabemasken
- Innen präzise – außen intuitiv

---

## Entwicklung

- Einführung einer Dokumentationsstruktur
- Einführung einer Roadmap
- Einführung eines Architekturprotokolls

---

# Nächste Version

Geplant für Version 1.1

- Einführung der Use Cases
- Fertigstellung des Prozesses "Investieren"
- Projektbereinigung
- Konsolidierung des Datenmodells