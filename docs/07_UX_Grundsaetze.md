1. Der Benutzer beschreibt Geschäftsprozesse

Nicht Datensätze.

Beispiele:

Investment anlegen
Auszahlung
Reinvestition
Transfer

Nicht:

Contract anlegen
WalletMovement anlegen
2. Keine Eingabe ableitbarer Informationen

Der Benutzer gibt niemals Informationen ein, die das System eindeutig bestimmen kann.

Beispiele:

Quellwallet
    ↓
Asset

Produkt
    ↓
Plattform

Plattform + Asset
    ↓
Plattformwallet
3. Das System entscheidet automatisch

Ist eine Entscheidung eindeutig, trifft sie das System.

Beispiele:

Plattformwallet automatisch anlegen
bestehendes Investment automatisch wählen
neues Investment automatisch anlegen
4. Nur notwendige Fragen stellen

Der Benutzer beantwortet ausschließlich Fragen, die nicht automatisch beantwortet werden können.

5. Assistent statt CRUD

Jede Seite führt durch einen Geschäftsprozess.

Nicht durch Tabellen.

6. Innen präzise – außen intuitiv

Intern:

Contract
WalletMovement

Außen:

Investment
Einzahlen
Auszahlen

Der Benutzer soll interne Begriffe möglichst nie sehen.

7. Sichtbarkeit statt Eingabe

Automatisch bestimmte Werte werden angezeigt.

Nicht eingegeben.

Beispiel:

Quellwallet

↓

Asset: EUR
8. Progressive Offenlegung

Nur Informationen anzeigen, wenn sie benötigt werden.

Beispiel:

Produkt

↓

Produktinformationen erscheinen

oder

Mehrere Investments?

↓

Dann Auswahl anzeigen.
9. Möglichst wenige Klicks

Immer die Variante mit den wenigsten notwendigen Eingaben wählen.

Beispiele:

eine Wallet → automatisch auswählen
ein Investment → automatisch verwenden
10. Konsistenz

Alle Geschäftsprozesse folgen derselben Struktur.

Beispiel:

Quelle

↓

Ziel

↓

Betrag

↓

Datum

↓

Bemerkung

↓

Speichern

Dadurch muss der Benutzer die Bedienung nur einmal lernen.

11. Validierung erst beim Speichern

Keine Fehlermeldungen, bevor der Benutzer seine Eingaben abgeschlossen hat.

Der Assistent führt den Benutzer zuerst durch den Prozess und validiert erst beim Abschluss.

12. Benutzerfehler verhindern

Die beste Fehlermeldung ist die, die gar nicht erst nötig wird.

Deshalb:

keine widersprüchlichen Eingaben zulassen,
Auswahlmöglichkeiten einschränken,
Werte automatisch übernehmen, wenn sie eindeutig sind.

13. Fachliche Sprache

Die Anwendung spricht die Sprache des Benutzers.

Nicht:

Contract
Entity
Movement

Sondern:

Investment
Auszahlung
Einzahlung
Wallet
Produkt

Das ist ein zentrales Prinzip aus dem Domain-Driven Design und passt hervorragend zu eurem Projekt.

14. Kontext statt Navigation

Der Benutzer soll möglichst nicht zwischen mehreren Seiten wechseln müssen, um einen Geschäftsprozess abzuschließen.

Alle für den Prozess relevanten Informationen werden im aktuellen Kontext angezeigt.

15. Ein Geschäftsprozess = eine Seite

Jede Seite hat genau einen fachlichen Zweck.

Beispiele:

💰 Investment anlegen
💸 Auszahlung
🔄 Reinvestition

Nicht:

Investment anlegen und
Investment bearbeiten und
Investment auswerten

Dadurch bleiben Seiten klein, verständlich und fokussiert.

16. Standardfälle optimieren

Die Oberfläche wird für den häufigsten Ablauf optimiert.

Seltene Sonderfälle dürfen einen zusätzlichen Schritt erfordern.

Beispiel:

Ein aktives Investment → automatisch verwenden.
Mehrere aktive Investments → Benutzer auswählen lassen.

Das macht den Alltag schneller, ohne Spezialfälle auszuschließen.