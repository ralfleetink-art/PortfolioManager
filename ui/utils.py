from decimal import Decimal


def format_date(value):
    if not value:
        return "-"

    return value.strftime("%d.%m.%Y")


def format_amount(value, asset=None):
    if value is None:
        text = "-"

    else:
        if isinstance(value, Decimal):
            value = float(value)

        text = (
            f"{value:,.2f}"
            .replace(",", "X")
            .replace(".", ",")
            .replace("X", ".")
        )

    if asset:
        return f"{text} {asset}"

    return text


def status_icon(status):
    icons = {
        "Aktiv": "🟢",
        "Beendet": "🔴",
        "Wartend": "🟡",
    }

    return icons.get(status, "⚪")


def movement_icon(movement_type):
    icons = {
        "Einzahlung": "⬇️",
        "Auszahlung": "⬆️",
        "Reinvestition": "🔄",
    }

    return icons.get(movement_type, "📌")


def wallet_icon(wallet_type):
    icons = {
        "Eigenes Wallet": "👛",
        "Plattform": "🌐",
        "Exchange": "💱",
        "Bank": "🏦",
        "Sonstiges": "📦",
    }

    return icons.get(wallet_type, "📦")