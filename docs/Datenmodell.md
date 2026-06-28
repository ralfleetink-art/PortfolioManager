# Datenmodell

## Grundsatz

Der Vertrag ist die zentrale Einheit der Anwendung.

Die Software bildet nicht jede Blockchain-Transaktion ab, sondern den wirtschaftlichen Lebenszyklus eines Investments.

## Hauptobjekte

1. Wallet
2. Asset
3. Plattform
4. Partner
5. Produkt
6. Vertrag
7. Vertragsereignis
8. Dokument
9. Historischer Kurs
10. Einstellung

## Architektur

Wallet
→ Plattform
→ Partner
→ Produkt
→ Vertrag
→ Ereignisse

Der Partner ist optional.

## Wichtige Regeln

- Jede neue Einzahlung erzeugt einen neuen Vertrag.
- Reinvestitionen können entweder einen neuen Vertrag erzeugen oder den bestehenden Vertrag erhöhen.
- Ein Vertrag hat genau ein Asset.
- Investmentwährung und Ertragswährung sind identisch.
- Nicht realisierte Gewinne werden nicht erfasst.
- Gewinne werden erst erfasst, wenn sie verarbeitet wurden.
- Kleine Investments dürfen als Sammelvertrag zusammengefasst werden.
- Jeder Vertrag kann eine eigene Einzahlungswallet und Auszahlungswallet haben.
- Jeder Vertrag kann eine Beschreibung und Notizen enthalten.
- Ein Vertrag hat nur drei Status: aktiv, beendet, storniert.