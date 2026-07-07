# Portfolio Manager

**Dokument:** Entscheidungen  
**Version:** 1.0

---

# 1. Zweck

Dieses Dokument hält wichtige fachliche, architektonische und UX-bezogene Entscheidungen fest.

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

## 2.13 Technische und fachliche Entscheidungen trennen

**Entscheidung**

Technische Entscheidungen trifft das System automatisch. Fachliche Entscheidungen trifft der Benutzer.

**Begründung**

Das System kennt viele Informationen bereits oder kann sie eindeutig ableiten. Der Benutzer entscheidet dort, wo mehrere fachlich richtige Alternativen existieren.

**Beispiele für technische Entscheidungen**

- Asset aus Quellwallet ableiten
- Plattform aus Produkt ableiten
- Plattform-Wallet bestimmen oder anlegen
- Contractnummer vergeben
- WalletMovement erzeugen

**Beispiele für fachliche Entscheidungen**

- Neues Investment anlegen oder bestehendes Investment erhöhen
- Welches Investment erhöht werden soll
- Teil- oder Vollauszahlung
- Zielwallet auswählen

---

## 2.14 Ableitbare Informationen werden nicht abgefragt

**Entscheidung**

Informationen, die eindeutig aus vorhandenen Daten abgeleitet werden können, werden dem Benutzer angezeigt, aber nicht zur Eingabe angeboten.

**Begründung**

Doppelte Eingaben erhöhen die Fehlerwahrscheinlichkeit und verschlechtern die Benutzerführung.

**Beispiele**

- Asset wird aus der Quellwallet übernommen.
- Plattform wird aus dem Produkt übernommen.
- Plattform-Wallet wird aus Plattform und Asset bestimmt.

---

## 2.15 UI-Komponenten kapseln Darstellung

**Entscheidung**

Wiederverwendbare Darstellungselemente werden in einer eigenen UI-Schicht umgesetzt.

**Begründung**

HTML, CSS und wiederkehrende Streamlit-Darstellung sollen nicht in einzelnen Seiten wiederholt werden. Änderungen am Erscheinungsbild erfolgen dadurch zentral.

**Beispiele**

- Summary Cards
- Abschnittsüberschriften
- Meldungen

---

## 2.16 Streamlit-Seiten enthalten keine Darstellungscodes

**Entscheidung**

Darstellungscode gehört in die UI-Komponenten.

**Begründung**

Streamlit-Seiten konzentrieren sich auf Benutzerführung und Ablauf eines Geschäftsprozesses. Die Darstellung wird durch die UI-Schicht übernommen.

**Verantwortlichkeiten**

- Pages: Benutzerführung
- UI Components: Darstellung
- Use Cases: Geschäftslogik
- Services: CRUD
- Models: Persistenzmodell

---

## 2.17 Dokumentation ist führend

**Entscheidung**

Vor der Implementierung neuer Geschäftsprozesse werden Fachlichkeit, Benutzerführung und Architektur dokumentiert und abgestimmt.

**Begründung**

Die Dokumentation definiert das gewünschte Verhalten der Anwendung. Der Code setzt diese Entscheidungen um.

**Reihenfolge**

1. Fachlicher Geschäftsprozess
2. UX
3. Architektur, falls erforderlich
4. Implementierung
5. Test
6. Git-Commit

---

## 2.18 Buchungsarten eines Investments

Entscheidung

Ein Investment besteht aus einer Folge von Buchungen. Jede Buchung besitzt eine fachliche Buchungsart.

Die zulässigen Buchungsarten sind:

Einzahlung
Auszahlung
Reinvestition

Begründung

Die Buchungsart beschreibt den fachlichen Geschäftsvorfall und bildet die Historie eines Investments ab. Dadurch bleibt der Lebenszyklus eines Investments für den Benutzer jederzeit nachvollziehbar.

Einzahlung

Eine Einzahlung erhöht das Investment.

Der Kapitalfluss erfolgt von einer Quellwallet in die Plattform-Wallet des Investments.

Quellwallet
      │
      ▼
Plattform-Wallet
Auszahlung

Eine Auszahlung reduziert oder beendet ein Investment.

Der Kapitalfluss erfolgt von der Plattform-Wallet in eine Zielwallet.

Plattform-Wallet
      │
      ▼
Zielwallet
Reinvestition

Eine Reinvestition erhöht ein Investment.

Der Kapitalfluss erfolgt direkt zwischen zwei Plattform-Wallets.

Plattform-Wallet
      │
      ▼
Plattform-Wallet

Der Benutzer entscheidet, ob die Reinvestition

ein neues Investment eröffnet oder
ein bestehendes Investment erhöht.

---

## 2.19 Ein Investment besteht aus Buchungen

Entscheidung

Ein Investment wird durch seine Buchungen beschrieben.

Begründung

Stammdaten wie Produkt, Asset oder Status beschreiben lediglich den Rahmen eines Investments. Den tatsächlichen Verlauf bilden die Buchungen ab.

Alle Veränderungen eines Investments erfolgen durch neue Buchungen.

Dadurch entsteht eine vollständige und nachvollziehbare Historie.

---
## 2.20 Investmentname

Entscheidung

Ein Investment besitzt keinen eigenen Namen.

Für den Benutzer wird ein Investment eindeutig durch die Kombination aus

Plattform
Produkt
Partner
Asset

identifiziert.

Interne technische Identifikatoren (z. B. Contractnummer) werden in der Benutzeroberfläche nicht angezeigt.

Begründung

Der Benutzer legt ein Investment genau über diese vier Informationen an und erkennt es später auch daran wieder. Die Oberfläche verwendet deshalb ausschließlich fachliche Identifikatoren.

## 2.20 Reinvestition

Ein Reinvestment kann ausschließlich auf die Plattform-Wallet erfolgen, aus der die Auszahlung des Investments stammt.


# 3. Zusammenfassung

Die Entscheidungen folgen einem gemeinsamen Prinzip:

Der Benutzer beschreibt die Realität.  
Die Anwendung erzeugt daraus konsistente Daten.

Das System übernimmt technische Entscheidungen.  
Der Benutzer trifft fachliche Entscheidungen.