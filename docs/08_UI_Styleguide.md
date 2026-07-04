# Portfolio Manager

**Dokument:** UI-Styleguide
**Version:** 1.0

---

# 1. Ziel

Der UI-Styleguide definiert die einheitliche Gestaltung der gesamten Anwendung.

Er dient als verbindliche Grundlage für:

* Entwicklung
* Benutzeroberfläche
* Benutzerhandbuch

Alle Seiten der Anwendung folgen denselben Gestaltungsregeln.

---

# 2. Symbole

## 2.1 Status

| Symbol | Bedeutung         |
| ------ | ----------------- |
| 🟢     | Aktiv             |
| 🔴     | Inaktiv / Beendet |

Der Status verwendet ausschließlich diese beiden Symbole.

---

## 2.2 Buchungen

| Symbol | Bedeutung     |
| ------ | ------------- |
| ⬇️     | Einzahlung    |
| ⬆️     | Auszahlung    |
| 🔄     | Reinvestition |

Diese Symbole beschreiben ausschließlich Buchungsarten.

---

## 2.3 Wallettypen

| Symbol | Bedeutung      |
| ------ | -------------- |
| 👛     | Eigenes Wallet |
| 🌐     | Plattform      |
| 💱     | Exchange       |
| 🏦     | Bank           |
| 📦     | Sonstiges      |

---

## 2.4 Aktionen

| Symbol | Bedeutung   |
| ------ | ----------- |
| 💾     | Speichern   |
| ❌      | Abbrechen   |
| ✏️     | Bearbeiten  |
| ➕      | Neu anlegen |
| 📄     | Übersicht   |
| 🗑️    | Löschen     |

---

## 2.5 Meldungen

| Symbol | Bedeutung   |
| ------ | ----------- |
| ✅      | Erfolg      |
| ℹ️     | Information |
| ⚠️     | Warnung     |
| 🚫     | Fehler      |

---

# 3. UI-Komponenten

Die Benutzeroberfläche besteht aus wiederverwendbaren Komponenten.

## 3.1 Generische Komponenten

Generische Komponenten enthalten keine Fachlogik.

Beispiele:

* `show_summary_card()`
* `show_section()`
* `show_success()`
* `show_info()`
* `show_error()`

Projektstruktur:

```text
ui/
    cards.py
    sections.py
    messages.py
```

---

## 3.2 Fachliche Komponenten

Fachliche Komponenten kennen die jeweilige Domäne.

Projektstruktur:

```text
ui/

    investment/
    wallet/
    portfolio/
    product/
```

Beispiele:

* `show_investment_header()`
* `show_wallet_movements()`
* `show_portfolio_summary()`

Dadurch bleiben die Streamlit-Seiten schlank und beschreiben hauptsächlich den Ablauf.

---

# 4. Karten

## Summary Card

Die Summary Card dient zur kompakten Darstellung von Informationen innerhalb von Eingabemasken.

Sie wird beispielsweise verwendet für:

* Investmentübersicht während einer Eingabe
* Walletinformationen
* Produktinformationen

---

## Investment Header

Der Investment Header beschreibt die Stammdaten eines Investments.

Er enthält:

* Produkt
* Contractnummer
* Status
* Plattform
* Partner
* Asset
* Zeitraum

---

## Wallet Card

Zeigt die wichtigsten Informationen einer Wallet.

---

# 5. Tabellen

Tabellen werden ausschließlich für die Darstellung vieler gleichartiger Datensätze verwendet.

Beispiele:

* Buchungen
* Walletbewegungen
* Portfolioübersichten

Tabellen werden nicht für Formulare oder Stammdaten verwendet.

---

## Buchungstabelle

Standardspalten:

| Spalte   | Inhalt                                           |
| -------- | ------------------------------------------------ |
| 📅 Datum | Buchungsdatum                                    |
| Art      | ⬇️ Einzahlung / ⬆️ Auszahlung / 🔄 Reinvestition |
| Betrag   | Betrag inklusive Asset                           |
| Verlauf  | Wallet → Wallet                                  |

Beispiel:

```text
📅 Datum      Art                 Betrag        Verlauf

04.07.2026    ⬇️ Einzahlung      100,00 USDT   👛 Ledger → 🌐 Bitget

06.07.2026    🔄 Reinvestition    75,00 USDT   🌐 Bitget → 🌐 Binance

10.07.2026    ⬆️ Auszahlung       25,00 USDT   🌐 Bitget → 👛 Ledger
```

---

# 6. Überschriften

Die Anwendung verwendet eine einheitliche Überschriftenhierarchie.

```text
# Seite

## Bereich

### Unterbereich

#### Karte oder Investment
```

Beispiele:

```text
#### 📦 Auswahl

#### 📋 Investmentübersicht

#### 💼 Buchung
```

---

# 7. Layout

## Investment

Ein Investment wird wie folgt dargestellt:

```text
#### Alpha Target 200 %

C000001 · 🟢 Aktiv

🌐 Bitget • 🤝 Trader Max • 💰 USDT

📅 04.07.2026 → -
```

Der Produktname bildet die primäre Überschrift.

Die Contractnummer dient ausschließlich der Identifikation.

---

## Buchungen

Die Buchungen folgen unmittelbar auf die Stammdaten.

Sie werden kompakt als Tabelle dargestellt.

Der Schwerpunkt liegt auf der Historie des Investments.

---

# 8. Grundsätze

Die gesamte Anwendung folgt den folgenden Gestaltungsregeln.

* Ein Symbol besitzt genau eine Bedeutung.
* Farben unterstützen Informationen, ersetzen sie jedoch nicht.
* Symbole ergänzen den Text und ersetzen ihn nicht.
* Wiederkehrende Elemente werden als UI-Komponenten umgesetzt.
* Generische UI-Komponenten enthalten keine Fachlogik.
* Fachliche UI-Komponenten werden nach Domänen organisiert.
* Tabellen dienen der Darstellung vieler gleichartiger Datensätze.
* Formulare zeigen nur Informationen, die für den aktuellen Schritt erforderlich sind.
* Die Benutzeroberfläche soll Informationen strukturieren, nicht wiederholen.

---

# 9. Zielbild

Die Benutzeroberfläche des Portfolio Managers soll:

* übersichtlich,
* konsistent,
* kompakt,
* fachlich verständlich und
* leicht erweiterbar

sein.

Die Gestaltung orientiert sich an der Sprache des Investors und nicht an der internen Datenstruktur.
