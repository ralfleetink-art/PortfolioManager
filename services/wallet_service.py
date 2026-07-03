from sqlalchemy.orm import joinedload

from database.database import SessionLocal
from database.models import Platform, Wallet


def _clean(value):
    if value is None:
        return None
    value = value.strip()
    return value if value else None


def create_wallet(name, wallet_type, asset_id, platform_id, description):
    db = SessionLocal()

    try:
        name = _clean(name)

        existing = db.query(Wallet).filter(Wallet.name == name).first()
        if existing:
            return False, "Eine Wallet mit diesem Namen existiert bereits."

        wallet = Wallet(
            name=name,
            wallet_type=wallet_type,
            asset_id=asset_id,
            platform_id=platform_id if wallet_type == "Plattform" else None,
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


def update_wallet(wallet_id, name, wallet_type, asset_id, platform_id, description, active):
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
        wallet.asset_id = asset_id
        wallet.platform_id = platform_id if wallet_type == "Plattform" else None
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

    wallet = (
        db.query(Wallet)
        .options(
            joinedload(Wallet.asset),
            joinedload(Wallet.platform),
        )
        .filter(Wallet.id == wallet_id)
        .first()
    )

    if not wallet:
        db.close()
        return None

    result = {
        "id": wallet.id,
        "name": wallet.name,
        "wallet_type": wallet.wallet_type,
        "asset_id": wallet.asset_id,
        "asset": wallet.asset.symbol if wallet.asset else "",
        "platform_id": wallet.platform_id,
        "platform": wallet.platform.name if wallet.platform else "",
        "description": wallet.description or "",
        "active": wallet.active,
    }

    db.close()
    return result


def list_wallets():
    db = SessionLocal()

    wallets = (
        db.query(Wallet)
        .options(
            joinedload(Wallet.asset),
            joinedload(Wallet.platform),
        )
        .order_by(Wallet.name)
        .all()
    )

    result = []

    for wallet in wallets:
        result.append(
            {
                "id": wallet.id,
                "name": wallet.name,
                "wallet_type": wallet.wallet_type,
                "asset_id": wallet.asset_id,
                "asset": wallet.asset.symbol if wallet.asset else "",
                "platform_id": wallet.platform_id,
                "platform": wallet.platform.name if wallet.platform else "",
                "description": wallet.description or "",
                "active": wallet.active,
            }
        )

    db.close()

    return result


def list_platforms():
    db = SessionLocal()

    platforms = (
        db.query(Platform)
        .filter(Platform.active == True)
        .order_by(Platform.name)
        .all()
    )

    result = [{"id": platform.id, "name": platform.name} for platform in platforms]

    db.close()

    return result


def list_active_wallets(asset_id, wallet_type=None):
    db = SessionLocal()

    query = (
        db.query(Wallet)
        .options(
            joinedload(Wallet.asset),
            joinedload(Wallet.platform),
        )
        .filter(Wallet.active == True)
        .filter(Wallet.asset_id == asset_id)
    )

    if wallet_type:
        query = query.filter(Wallet.wallet_type == wallet_type)

    wallets = query.order_by(Wallet.name).all()

    result = []

    for wallet in wallets:
        result.append(
            {
                "id": wallet.id,
                "name": wallet.name,
                "wallet_type": wallet.wallet_type,
                "asset_id": wallet.asset_id,
                "asset": wallet.asset.symbol,
                "platform_id": wallet.platform_id,
                "platform": wallet.platform.name if wallet.platform else "",
            }
        )

    db.close()

    return result

def list_active_wallets(asset_id, wallet_type=None):
    db = SessionLocal()

    query = (
        db.query(Wallet)
        .options(
            joinedload(Wallet.asset),
            joinedload(Wallet.platform),
        )
        .filter(Wallet.active == True)
        .filter(Wallet.asset_id == asset_id)
    )

    if wallet_type:
        query = query.filter(Wallet.wallet_type == wallet_type)

    wallets = query.order_by(Wallet.name).all()

    result = []

    for wallet in wallets:
        result.append(
            {
                "id": wallet.id,
                "name": wallet.name,
                "wallet_type": wallet.wallet_type,
                "asset_id": wallet.asset_id,
                "asset": wallet.asset.symbol if wallet.asset else "",
                "platform_id": wallet.platform_id,
                "platform": wallet.platform.name if wallet.platform else "",
            }
        )

    db.close()

    return result