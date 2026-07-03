from sqlalchemy.orm import joinedload

from database.database import SessionLocal
from database.models import WalletMovement


def create_wallet_movement(
    db,
    from_wallet_id,
    to_wallet_id,
    asset_id,
    contract_id,
    date,
    movement_type,
    amount,
    closes_contract=False,
    note=None,
):

    try:
        movement = WalletMovement(
            from_wallet_id=from_wallet_id,
            to_wallet_id=to_wallet_id,
            asset_id=asset_id,
            contract_id=contract_id,
            date=date,
            movement_type=movement_type,
            amount=amount,
            closes_contract=closes_contract,
            note=note,
        )

        db.add(movement)
        db.commit()

        return True, movement.id

    except Exception as error:
        db.rollback()
        return False, str(error)

    finally:
        db.close()


def get_wallet_movement(movement_id):
    db = SessionLocal()

    movement = (
        db.query(WalletMovement)
        .options(
            joinedload(WalletMovement.from_wallet),
            joinedload(WalletMovement.to_wallet),
            joinedload(WalletMovement.asset),
            joinedload(WalletMovement.contract),
        )
        .filter(WalletMovement.id == movement_id)
        .first()
    )

    if not movement:
        db.close()
        return None

    result = {
        "id": movement.id,
        "from_wallet_id": movement.from_wallet_id,
        "from_wallet": movement.from_wallet.name,
        "to_wallet_id": movement.to_wallet_id,
        "to_wallet": movement.to_wallet.name,
        "asset_id": movement.asset_id,
        "asset": movement.asset.symbol,
        "contract_id": movement.contract_id,
        "date": movement.date,
        "movement_type": movement.movement_type,
        "amount": movement.amount,
        "closes_contract": movement.closes_contract,
        "note": movement.note or "",
    }

    db.close()

    return result


def list_wallet_movements(contract_id=None):
    db = SessionLocal()

    query = (
        db.query(WalletMovement)
        .options(
            joinedload(WalletMovement.from_wallet),
            joinedload(WalletMovement.to_wallet),
            joinedload(WalletMovement.asset),
            joinedload(WalletMovement.contract),
        )
    )

    if contract_id is not None:
        query = query.filter(WalletMovement.contract_id == contract_id)

    movements = (
        query
        .order_by(WalletMovement.date, WalletMovement.id)
        .all()
    )

    result = []

    for movement in movements:
        result.append(
            {
                "id": movement.id,
                "from_wallet_id": movement.from_wallet_id,
                "from_wallet": movement.from_wallet.name,
                "to_wallet_id": movement.to_wallet_id,
                "to_wallet": movement.to_wallet.name,
                "asset_id": movement.asset_id,
                "asset": movement.asset.symbol,
                "contract_id": movement.contract_id,
                "date": movement.date,
                "movement_type": movement.movement_type,
                "amount": movement.amount,
                "closes_contract": movement.closes_contract,
                "note": movement.note or "",
            }
        )

    db.close()

    return result