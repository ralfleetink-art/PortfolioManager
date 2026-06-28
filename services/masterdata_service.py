from database.database import SessionLocal
from database.models import Asset, Wallet


def create_asset(symbol, name):
    db = SessionLocal()
    item = Asset(symbol=symbol.upper(), name=name)
    db.add(item)
    db.commit()
    db.close()


def list_assets():
    db = SessionLocal()
    items = db.query(Asset).order_by(Asset.symbol).all()
    db.close()
    return items


def create_wallet(name, description=None):
    db = SessionLocal()
    item = Wallet(name=name, description=description)
    db.add(item)
    db.commit()
    db.close()


def list_wallets():
    db = SessionLocal()
    items = db.query(Wallet).order_by(Wallet.name).all()
    db.close()
    return items