from datetime import date


def filter_wallet_movements(movements, filters):
    wallet = filters["wallet"]
    show_investments = filters["show_investments"]
    direction = filters["direction"]
    asset = filters["asset"]
    date_from = filters["date_from"]
    date_to = filters["date_to"]

    result = []

    for movement in movements:

        # Investment-Walletbewegungen
        if (
            not show_investments
            and movement["movement_type"] != "Transfer"
        ):
            continue

        # Wallet
        if wallet != "Alle":
            if (
                movement["from_wallet"] != wallet
                and movement["to_wallet"] != wallet
            ):
                continue

        # Asset
        if asset != "Alle":
            if movement["asset"] != asset:
                continue

        # Zeitraum
        if date_from and movement["date"] < date_from:
            continue

        if date_to and movement["date"] > date_to:
            continue

        # Status
        movement["status"] = (
            "🔓 Transfer"
            if movement["movement_type"] == "Transfer"
            else "🔒 Investment"
        )

        # Richtung
        if wallet == "Alle":
            movement["direction"] = "🔁 Bewegung"

        elif movement["from_wallet"] == wallet:
            movement["direction"] = "⬆️ Ausgang"

        else:
            movement["direction"] = "⬇️ Eingang"

        # Richtungsfilter
        if direction == "Eingang":
            if movement["direction"] != "⬇️ Eingang":
                continue

        if direction == "Ausgang":
            if movement["direction"] != "⬆️ Ausgang":
                continue

        result.append(movement)

    result.sort(
        key=lambda movement: (
            movement["date"],
            movement["id"],
        ),
        reverse=True,
    )

    return result