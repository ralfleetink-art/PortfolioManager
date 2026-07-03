from database.database import SessionLocal
from database.models import Asset


def list_active_assets():
    db = SessionLocal()

    assets = (
        db.query(Asset)
        .filter(Asset.active == True)
        .order_by(Asset.symbol)
        .all()
    )

    result = []

    for asset in assets:
        result.append(
            {
                "id": asset.id,
                "symbol": asset.symbol,
                "name": asset.name,
            }
        )

    db.close()

    return result