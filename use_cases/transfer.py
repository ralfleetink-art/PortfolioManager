from database.database import SessionLocal

from services.wallet_movement_service import (
    create_wallet_movement,
    delete_wallet_movement,
    get_wallet_movement_entity,
    update_wallet_movement,
)
from services.wallet_service import get_wallet


def create_transfer(
    from_wallet_id,
    to_wallet_id,
    amount,
    booking_date,
    note=None,
):
    db = SessionLocal()

    try:
        success, message, from_wallet, to_wallet = _validate_transfer(
            from_wallet_id,
            to_wallet_id,
        )

        if not success:
            return False, message

        create_wallet_movement(
            db=db,
            from_wallet_id=from_wallet["id"],
            to_wallet_id=to_wallet["id"],
            asset_id=from_wallet["asset_id"],
            contract_id=None,
            date=booking_date,
            movement_type="Transfer",
            amount=amount,
            closes_contract=False,
            note=note,
        )

        db.commit()

        return True, "Transfer wurde gespeichert."

    except Exception as error:
        db.rollback()
        return False, str(error)

    finally:
        db.close()


def update_transfer(
    movement_id,
    from_wallet_id,
    to_wallet_id,
    amount,
    booking_date,
    note=None,
):
    db = SessionLocal()

    try:
        movement = get_wallet_movement_entity(db, movement_id)

        if not movement:
            return False, "Transfer wurde nicht gefunden."

        if movement.movement_type != "Transfer":
            return False, "Nur Transfers können hier bearbeitet werden."

        success, message, from_wallet, to_wallet = _validate_transfer(
            from_wallet_id,
            to_wallet_id,
        )

        if not success:
            return False, message

        update_wallet_movement(
            db=db,
            movement=movement,
            from_wallet_id=from_wallet["id"],
            to_wallet_id=to_wallet["id"],
            asset_id=from_wallet["asset_id"],
            contract_id=None,
            date=booking_date,
            movement_type="Transfer",
            amount=amount,
            closes_contract=False,
            note=note,
        )

        db.commit()

        return True, "Transfer wurde aktualisiert."

    except Exception as error:
        db.rollback()
        return False, str(error)

    finally:
        db.close()


def delete_transfer(movement_id):
    db = SessionLocal()

    try:
        movement = get_wallet_movement_entity(db, movement_id)

        if not movement:
            return False, "Transfer wurde nicht gefunden."

        if movement.movement_type != "Transfer":
            return False, "Nur Transfers können hier gelöscht werden."

        delete_wallet_movement(
            db=db,
            movement=movement,
        )

        db.commit()

        return True, "Transfer wurde gelöscht."

    except Exception as error:
        db.rollback()
        return False, str(error)

    finally:
        db.close()


def _validate_transfer(
    from_wallet_id,
    to_wallet_id,
):
    from_wallet = get_wallet(from_wallet_id)
    to_wallet = get_wallet(to_wallet_id)

    if not from_wallet:
        return False, "Quellwallet wurde nicht gefunden.", None, None

    if not to_wallet:
        return False, "Zielwallet wurde nicht gefunden.", None, None

    if from_wallet["id"] == to_wallet["id"]:
        return (
            False,
            "Quellwallet und Zielwallet dürfen nicht identisch sein.",
            None,
            None,
        )

    if from_wallet["wallet_type"] == "Plattform":
        return (
            False,
            "Plattform-Wallets sind als Quellwallet nicht zulässig.",
            None,
            None,
        )

    if to_wallet["wallet_type"] == "Plattform":
        return (
            False,
            "Plattform-Wallets sind als Zielwallet nicht zulässig.",
            None,
            None,
        )

    if from_wallet["asset_id"] != to_wallet["asset_id"]:
        return (
            False,
            "Quell- und Zielwallet müssen dasselbe Asset besitzen.",
            None,
            None,
        )

    return True, "", from_wallet, to_wallet