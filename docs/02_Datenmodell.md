# Portfolio Manager

**Dokument:** Datenmodell  
**Version:** 1.0

---

# Dokumente

Dieses Dokument ist Teil der Projektdokumentation.

- 00_Vision.md
- 01_Architektur.md
- **02_Datenmodell.md**
- 03_Geschaeftsprozesse.md
- 04_Entscheidungen.md
- 05_Roadmap.md
- 06_Changelog.md

---

# 1. Ziel

Dieses Dokument beschreibt das fachliche Datenmodell des Portfolio Managers.

Es beschreibt die Realität eines Investors und ist unabhängig von der technischen Implementierung.

---

# 2. Überblick

Der Portfolio Manager basiert auf sieben zentralen Entitäten.

```
Partner
    │
    ▼
Plattform
    │
    ▼
Produkt
    │
    ▼
Investment
    │
    ▼
Walletbewegung

Wallet
    │
    ▼
Asset
```

Die Beziehungen werden ausschließlich aus Sicht des Investors beschrieben.

---

# 3. Asset

## Bedeutung

Ein Asset beschreibt den Vermögenswert, in dem investiert wird.

Beispiele

- EUR
- USD
- BTC
- ETH
- USDT

## Eigenschaften

- Symbol
- Name
- Aktiv

## Regeln

- Assets werden zentral verwaltet.
- Ein Investment besitzt genau ein Asset.
- Eine Wallet besitzt genau ein Asset.
- Walletbewegungen besitzen genau ein Asset.

---

# 4. Plattform

## Bedeutung

Eine Plattform beschreibt den Anbieter eines Investments.

Beispiele

- Bondora
- Bitget Earn
- Binance Earn

## Eigenschaften

- Name
- Aktiv

## Regeln

- Eine Plattform besitzt Produkte.
- Eine Plattform besitzt Plattform-Wallets.
- Eine Plattform kann mehrere Partner unterstützen.

---

# 5. Partner

## Bedeutung

Ein Partner beschreibt einen Trader oder Vermittler.

Die Zuordnung ist optional.

## Eigenschaften

- Name
- Aktiv

## Regeln

- Ein Partner kann auf mehreren Plattformen tätig sein.
- Ein Produkt kann genau einen Partner besitzen.

---

# 6. Produkt

## Bedeutung

Ein Produkt beschreibt eine Investitionsmöglichkeit.

Es definiert die Rahmenbedingungen eines Investments.

## Eigenschaften

- Name
- Plattform
- Partner (optional)
- Renditemodell
- Beendigungsmodell
- Beschreibung
- Aktiv

## Regeln

- Ein Produkt besitzt kein Asset.
- Das Asset wird erst beim Investment festgelegt.
- Mehrere Investments können dasselbe Produkt verwenden.

---

# 7. Wallet

## Bedeutung

Eine Wallet beschreibt einen realen Ort, an dem Vermögenswerte liegen.

Beispiele

- Sparkasse
- Ledger
- Bitget Spot
- Bitget Earn USDT

## Eigenschaften

- Name
- Wallettyp
- Plattform (optional)
- Asset
- Beschreibung
- Aktiv

## Regeln

- Jede Wallet besitzt genau ein Asset.
- Plattform-Wallets gehören genau einer Plattform.
- Walletbestände entstehen ausschließlich aus Walletbewegungen.

---

# 8. Investment

*(technische Entität: Contract)*

## Bedeutung

Ein Investment beschreibt die Beteiligung an einem Produkt.

Es besitzt einen Lebenszyklus.

## Eigenschaften

- Produkt
- Asset
- Beginn
- Ende
- Status
- Notiz

## Regeln

- Ein Investment entsteht durch die erste Investition.
- Das Startdatum wird automatisch gesetzt.
- Das Enddatum wird automatisch gesetzt.
- Der Status wird automatisch gepflegt.
- Ein Investment kann mehrfach erhöht werden.
- Ein Investment besitzt keine gespeicherte Investitionssumme.

---

# 9. Walletbewegung

*(technische Entität: WalletMovement)*

## Bedeutung

Eine Walletbewegung beschreibt jede Bewegung eines Assets zwischen zwei Wallets.

Sie ist die zentrale fachliche Entität des Systems.

Alle Kapitalbewegungen werden ausschließlich über Walletbewegungen dokumentiert.

## Eigenschaften

- Quellwallet
- Zielwallet
- Asset
- Datum
- Betrag
- Investment (optional)
- Vertragsende
- Bemerkung

## Beispiele

- Investition
- Auszahlung
- Reinvestition
- Transfer

## Regeln

- Jede Bewegung besitzt genau eine Quellwallet.
- Jede Bewegung besitzt genau eine Zielwallet.
- Jede Bewegung besitzt genau ein Asset.
- Ist eine Plattform-Wallet beteiligt, muss ein Investment angegeben werden.
- Eine Walletbewegung kann ein Investment beenden.

---

# 10. Beziehungen

## Partner

Ein Partner kann mehreren Produkten zugeordnet sein.

---

## Plattform

Eine Plattform besitzt mehrere Produkte und mehrere Plattform-Wallets.

---

## Produkt

Ein Produkt kann beliebig viele Investments besitzen.

---

## Investment

Ein Investment besitzt genau ein Produkt.

Ein Investment besitzt genau ein Asset.

Ein Investment besitzt beliebig viele Walletbewegungen.

---

## Wallet

Eine Wallet kann an beliebig vielen Walletbewegungen beteiligt sein.

---

## Asset

Ein Asset wird von Wallets, Investments und Walletbewegungen verwendet.

---

# 11. Abgeleitete Informationen

Die folgenden Informationen werden nicht gespeichert.

Sie werden jederzeit aus den Walletbewegungen berechnet.

- investiertes Kapital
- zurückgeflossenes Kapital
- reinvestiertes Kapital
- aktuelles Investmentvolumen
- Walletbestände
- Portfolio
- Cashflow
- Performance

---

# 12. Bewusste Modellentscheidungen

## Keine ContractMovement

Eine zusätzliche Entität für Vertragsbewegungen existiert bewusst nicht.

Alle Informationen lassen sich eindeutig aus den Walletbewegungen ableiten.

---

## Keine geplanten Investments

Es werden ausschließlich tatsächlich ausgeführte Vorgänge dokumentiert.

---

## Keine manuelle Vertragsaktivierung

Ein Investment wird durch die erste Investition automatisch aktiv.

---

## Keine manuelle Vertragsbeendigung

Ein Investment endet durch die letzte Auszahlung.

---

## Keine redundanten Summen

Alle Summen werden aus den Walletbewegungen berechnet.

Sie werden nicht zusätzlich gespeichert.

---

# 13. Zusammenfassung

Das Datenmodell bildet ausschließlich die Realität des Investors ab.

Die zentrale Entität des Systems ist die Walletbewegung.

Alle Zustände und Auswertungen entstehen aus den tatsächlich dokumentierten Ereignissen.

Damit folgt das Modell konsequent den Grundprinzipien des Portfolio Managers:

- Single Source of Truth
- Ereignisse erzeugen Zustände
- Realität statt Planung
- Prozesse statt Dateneingabe