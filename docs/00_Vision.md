# Portfolio Manager

**Dokument:** Vision  
**Version:** 1.0

---

# 1. Ziel

Der Portfolio Manager ist eine Anwendung zur Verwaltung privater Kapitalanlagen.

Die Anwendung unterstützt Investoren dabei, ihre Investments einfach, nachvollziehbar und dauerhaft zu dokumentieren. Sie bildet ausschließlich die Realität des Investors ab und nicht die interne Sicht eines Produktanbieters.

Der Schwerpunkt liegt auf einer einfachen Bedienung, einer konsistenten Datenhaltung und aussagekräftigen Auswertungen.

---

# 2. Leitidee
Der Benutzer denkt in Investments. Das System denkt in Contracts, Wallets und WalletMovements

Der Benutzer arbeitet nicht mit Datenbankobjekten, sondern mit seinen täglichen Aufgaben.

Die Anwendung führt den Benutzer durch Geschäftsprozesse und übernimmt alle Entscheidungen, die eindeutig aus diesen Prozessen ableitbar sind.

Der Benutzer beschreibt lediglich, was tatsächlich passiert ist.

Die Anwendung weiß, welche Daten daraus entstehen.

---

# 3. Zielgruppe

Der Portfolio Manager richtet sich an private Investoren, die Kapital auf unterschiedlichen Plattformen investieren und ihre Investments langfristig verwalten möchten.

Typische Anwendungsfälle sind:

- Investitionen in Plattformen
- Lending
- Staking
- Trading-Produkte
- Festzinsprodukte
- ähnliche Kapitalanlagen

---

# 4. Grundprinzipien

Die Anwendung folgt den folgenden Grundsätzen.

## Prozesse statt Dateneingabe

Der Benutzer arbeitet mit Geschäftsprozessen wie

- Investieren
- Auszahlen
- Reinvestieren
- Transferieren

und nicht mit technischen Datensätzen.

---

## Innen präzise – außen intuitiv

Das Datenmodell verwendet fachlich präzise Begriffe.

Die Benutzeroberfläche verwendet die Sprache des Investors.

Beispielsweise heißt die Entität intern **Contract**, während der Benutzer mit **Investments** arbeitet.

---

## Ereignisse erzeugen Zustände

Die Anwendung speichert Ereignisse.

Zustände werden daraus automatisch abgeleitet.

Beispiele:

- Eine erste Investition aktiviert einen Vertrag.
- Eine Auszahlung mit Vertragsende beendet den Vertrag.
- Investiertes Kapital ergibt sich aus den Buchungen.

---

## Single Source of Truth

Jede Information wird nur einmal gespeichert.

Alle weiteren Informationen werden daraus berechnet.

Redundante Daten werden grundsätzlich vermieden.

---

## Realität statt Planung

Die Anwendung dokumentiert ausschließlich tatsächlich ausgeführte Vorgänge.

Geplante Investments oder Zielbeträge gehören nicht zum Modell.

---

## Modellierung aus Sicht des Investors

Es werden nur Informationen modelliert, die für den Investor einen Mehrwert besitzen.

Interne Eigenschaften eines Produktanbieters werden nicht übernommen, sofern sie für die Verwaltung des eigenen Vermögens keine Bedeutung haben.

---

# 5. Nichtziele

Der Portfolio Manager ist bewusst keine

- Buchhaltungssoftware
- Handelsplattform
- Steuersoftware
- Produktverwaltung eines Anbieters
- CRM-Anwendung

Er dient ausschließlich der persönlichen Verwaltung von Investments.

---

# 6. Qualitätsziele

Die Anwendung soll

- einfach zu bedienen sein,
- möglichst wenige Eingaben verlangen,
- konsistente Daten erzeugen,
- automatisch fachliche Regeln anwenden,
- langfristig wartbar sein,
- nachvollziehbare Auswertungen ermöglichen.

---

# 7. Leitsatz

> Der Benutzer beschreibt, was er getan hat.  
> Die Anwendung weiß, was das bedeutet.