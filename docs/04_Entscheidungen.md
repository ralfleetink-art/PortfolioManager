# Portfolio Manager

**Dokument:** Entscheidungen  
**Version:** 1.0

---

# 1. Zweck

Dieses Dokument hält wichtige fachliche und architektonische Entscheidungen fest.

Es beschreibt nicht nur, was entschieden wurde, sondern auch warum.

---

# 2. Entscheidungen

## 2.1 Prozesse statt CRUD

**Entscheidung**

Der Benutzer arbeitet mit Geschäftsprozessen wie Investieren, Auszahlen, Reinvestieren und Transferieren.

**Begründung**

Der Benutzer denkt nicht in Datenbanktabellen, sondern in fachlichen Handlungen.

---

## 2.2 Eine zentrale Bewegungsentität

**Entscheidung**

Es gibt nur eine Bewegungsentität: Walletbewegung.

**Begründung**

Alle Kapital- und Assetbewegungen lassen sich als Bewegung zwischen zwei Wallets beschreiben.

---

## 2.3 Keine ContractMovement

**Entscheidung**

Eine separate Vertragsbewegung existiert nicht.

**Begründung**

Vertragsinformationen werden aus Walletbewegungen abgeleitet. Eine zusätzliche Entität würde Redundanz erzeugen.

---

## 2.4 Keine gespeicherten Beträge im Investment

**Entscheidung**

Investiertes Kapital, zurückgeflossenes Kapital und aktuelles Investmentvolumen werden nicht gespeichert.

**Begründung**

Diese Werte ergeben sich aus Walletbewegungen.

---

## 2.5 Vertragsstatus wird automatisch gesetzt

**Entscheidung**

Der Benutzer pflegt den Status eines Investments nicht manuell.

**Begründung**

Der Status ergibt sich aus fachlichen Ereignissen.

- Wartend nach technischer Anlage
- Aktiv nach erster Investition
- Beendet nach Auszahlung mit Vertragsende

---

## 2.6 Start- und Enddatum werden automatisch gesetzt

**Entscheidung**

Startdatum und Enddatum werden durch Buchungen gesetzt.

**Begründung**

Der Beginn entsteht durch die erste Investition. Das Ende entsteht durch Auszahlung oder Reinvestition mit Vertragsende.

---

## 2.7 Plattformen sind Referenzen

**Entscheidung**

Plattformen werden zentral gepflegt und referenziert.

**Begründung**

Freitext würde Inkonsistenzen erzeugen.

---

## 2.8 Wallets referenzieren Plattformen nur bei Bedarf

**Entscheidung**

Eine Wallet kann einer Plattform zugeordnet sein.

**Begründung**

Nur Plattform-Wallets benötigen diese Zuordnung.

---

## 2.9 Eine Plattform-Wallet pro Asset

**Entscheidung**

Für jede Kombination aus Plattform und Asset existiert genau eine Plattform-Wallet.

**Begründung**

Dadurch kann die Anwendung Zielwallets automatisch bestimmen.

---

## 2.10 Produkt besitzt kein Asset

**Entscheidung**

Das Asset gehört zum Investment, nicht zum Produkt.

**Begründung**

Ein Produkt beschreibt die Rahmenbedingungen. Der Investor entscheidet beim Investment, in welchem Asset investiert wird.

---

## 2.11 Investment statt Vertrag in der Oberfläche

**Entscheidung**

Die Oberfläche verwendet den Begriff Investment.

**Begründung**

Investment entspricht der Sprache des Investors. Intern bleibt die Entität Contract.

---

## 2.12 Use Cases für Geschäftslogik

**Entscheidung**

Geschäftslogik wird in Use Cases umgesetzt.

**Begründung**

CRUD-Services bleiben einfach. Prozesse wie Investieren orchestrieren mehrere Entitäten.

---

# 3. Zusammenfassung

Die Entscheidungen folgen einem gemeinsamen Prinzip:

Der Benutzer beschreibt die Realität.  
Die Anwendung erzeugt daraus konsistente Daten.