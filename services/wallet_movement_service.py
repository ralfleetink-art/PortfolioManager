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
    db.flush()

    return movement


def update_wallet_movement(
    db,
    movement,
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
    movement.from_wallet_id = from_wallet_id
    movement.to_wallet_id = to_wallet_id
    movement.asset_id = asset_id
    movement.contract_id = contract_id
    movement.date = date
    movement.movement_type = movement_type
    movement.amount = amount
    movement.closes_contract = closes_contract
    movement.note = note

    db.flush()

    return movement


def delete_wallet_movement(db, movement):
    db.delete(movement)
    db.flush()


def get_wallet_movement_entity(db, movement_id):
    return (
        db.query(WalletMovement)
        .filter(WalletMovement.id == movement_id)
        .first()
    )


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

    result = _movement_to_dict(movement)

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
        .order_by(
            WalletMovement.date,
            WalletMovement.id,
        )
        .all()
    )

    result = [_movement_to_dict(movement) for movement in movements]

    db.close()

    return result


def list_wallet_transfers():
    db = SessionLocal()

    movements = (
        db.query(WalletMovement)
        .options(
            joinedload(WalletMovement.from_wallet),
            joinedload(WalletMovement.to_wallet),
            joinedload(WalletMovement.asset),
        )
        .filter(WalletMovement.movement_type == "Transfer")
        .order_by(
            WalletMovement.date.desc(),
            WalletMovement.id.desc(),
        )
        .all()
    )

    result = [_movement_to_dict(movement) for movement in movements]

    db.close()

    return result


def _movement_to_dict(movement):
    return {
        "id": movement.id,
        "from_wallet_id": movement.from_wallet_id,
        "from_wallet": (
            movement.from_wallet.name
            if movement.from_wallet
            else ""
        ),
        "from_wallet_type": (
            movement.from_wallet.wallet_type
            if movement.from_wallet
            else ""
        ),
        "to_wallet_id": movement.to_wallet_id,
        "to_wallet": (
            movement.to_wallet.name
            if movement.to_wallet
            else ""
        ),
        "to_wallet_type": (
            movement.to_wallet.wallet_type
            if movement.to_wallet
            else ""
        ),
        "asset_id": movement.asset_id,
        "asset": (
            movement.asset.symbol
            if movement.asset
            else ""
        ),
        "contract_id": movement.contract_id,
        "date": movement.date,
        "movement_type": movement.movement_type,
        "amount": movement.amount,
        "closes_contract": movement.closes_contract,
        "note": movement.note or "",
    }