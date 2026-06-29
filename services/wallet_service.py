from database.database import SessionLocal
from database.models import Wallet


def _clean(value):
    if value is None:
        return None
    value = value.strip()
    return value if value else None


def create_wallet(name, wallet_type, description):
    db = SessionLocal()
    try:
        name = _clean(name)

        existing = db.query(Wallet).filter(Wallet.name == name).first()
        if existing:
            return False, "Eine Wallet mit diesem Namen existiert bereits."

        wallet = Wallet(
            name=name,
            wallet_type=wallet_type,
            description=_clean(description),
            active=True,
        )

        db.add(wallet)
        db.commit()
        return True, "Wallet gespeichert."

    except Exception as error:
        db.rollback()
        return False, str(error)

    finally:
        db.close()


def update_wallet(wallet_id, name, wallet_type, description, active):
    db = SessionLocal()
    try:
        wallet = db.get(Wallet, wallet_id)

        if not wallet:
            return False, "Wallet wurde nicht gefunden."

        name = _clean(name)

        duplicate = (
            db.query(Wallet)
            .filter(Wallet.name == name)
            .filter(Wallet.id != wallet_id)
            .first()
        )

        if duplicate:
            return False, "Eine Wallet mit diesem Namen existiert bereits."

        wallet.name = name
        wallet.wallet_type = wallet_type
        wallet.description = _clean(description)
        wallet.active = active

        db.commit()
        return True, "Wallet aktualisiert."

    except Exception as error:
        db.rollback()
        return False, str(error)

    finally:
        db.close()


def get_wallet(wallet_id):
    db = SessionLocal()
    wallet = db.get(Wallet, wallet_id)

    if not wallet:
        db.close()
        return None

    result = {
        "id": wallet.id,
        "name": wallet.name,
        "wallet_type": wallet.wallet_type,
        "description": wallet.description or "",
        "active": wallet.active,
    }

    db.close()
    return result


def list_wallets():
    db = SessionLocal()

    wallets = db.query(Wallet).order_by(Wallet.name).all()

    result = []
    for wallet in wallets:
        result.append(
            {
                "id": wallet.id,
                "name": wallet.name,
                "wallet_type": wallet.wallet_type,
                "description": wallet.description or "",
                "active": wallet.active,
            }
        )

    db.close()
    return result