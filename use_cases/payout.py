from decimal import Decimal

from database.database import SessionLocal
from database.models import Contract, Wallet
from services.wallet_movement_service import create_wallet_movement


def payout(
    contract_id,
    booking_date,
    targets,
    closes_contract=False,
    note=None,
):
    db = SessionLocal()

    try:
        contract = db.get(Contract, contract_id)
        if not contract:
            return False, "Investment wurde nicht gefunden."

        if contract.status != "Aktiv":
            return False, "Nur aktive Investments können ausgezahlt werden."

        if not targets:
            return False, "Bitte mindestens eine Zielwallet angeben."

        platform_wallet = get_platform_wallet(db, contract)

        if not platform_wallet:
            return False, "Plattform-Wallet des Investments wurde nicht gefunden."

        for target in targets:
            target_amount = Decimal(str(target["amount"]))

            if target_amount <= 0:
                return False, "Teilbeträge müssen größer als 0 sein."

            target_wallet = db.get(Wallet, target["wallet_id"])

            if not target_wallet:
                return False, "Eine Zielwallet wurde nicht gefunden."

            if target_wallet.asset_id != contract.asset_id:
                return False, "Alle Zielwallets müssen dasselbe Asset wie das Investment besitzen."

        for target in targets:
            target_wallet = db.get(Wallet, target["wallet_id"])
            target_amount = Decimal(str(target["amount"]))

            movement_type = (
                "Reinvestition"
                if target_wallet.id == platform_wallet.id
                else "Auszahlung"
            )

            create_wallet_movement(
                db=db,
                from_wallet_id=platform_wallet.id,
                to_wallet_id=target_wallet.id,
                asset_id=contract.asset_id,
                contract_id=contract.id,
                date=booking_date,
                movement_type=movement_type,
                amount=target_amount,
                closes_contract=closes_contract,
                note=note,
            )

        if closes_contract:
            contract.status = "Beendet"
            contract.end_date = booking_date
            db.flush()

        db.commit()

        return True, "Investment-Auszahlung gespeichert."

    except Exception as error:
        db.rollback()
        return False, str(error)

    finally:
        db.close()


def get_platform_wallet(db, contract):
    return (
        db.query(Wallet)
        .filter(Wallet.wallet_type == "Plattform")
        .filter(Wallet.platform_id == contract.product.platform_id)
        .filter(Wallet.asset_id == contract.asset_id)
        .first()
    )