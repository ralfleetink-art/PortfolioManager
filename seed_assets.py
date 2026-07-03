from database.database import SessionLocal
from database.models import Asset


ASSETS = [
    ("EUR", "Euro"),
    ("USD", "US-Dollar"),
    ("USDT", "Tether"),
    ("USDC", "USD Coin"),
    ("BTC", "Bitcoin"),
    ("ETH", "Ethereum"),
]


db = SessionLocal()

try:
    for symbol, name in ASSETS:
        existing = db.query(Asset).filter(Asset.symbol == symbol).first()

        if not existing:
            db.add(
                Asset(
                    symbol=symbol,
                    name=name,
                    active=True,
                )
            )

    db.commit()
    print("Assets wurden angelegt.")

except Exception as error:
    db.rollback()
    print(error)

finally:
    db.close()