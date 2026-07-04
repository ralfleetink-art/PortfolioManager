from database.database import SessionLocal
from database.models import Contract, Product, Wallet, WalletMovement
from services.contract_service import create_contract, activate_contract


def invest(
    product_id,
    from_wallet_id,
    amount,
    booking_date,
    investment_action,
    contract_id=None,
    note=None,
):
    db = SessionLocal()

    try:
        product = db.get(Product, product_id)
        if not product:
            return False, "Produkt wurde nicht gefunden."

        from_wallet = db.get(Wallet, from_wallet_id)
        if not from_wallet:
            return False, "Quellwallet wurde nicht gefunden."

        if from_wallet.wallet_type == "Plattform":
            return False, "Die Quellwallet darf keine Plattform-Wallet sein."

        asset = from_wallet.asset

        platform_wallet = get_or_create_platform_wallet(
            db=db,
            product=product,
            asset=asset,
        )

        if investment_action == "new":
            contract = create_contract(
                db=db,
                product_id=product.id,
                asset_id=asset.id,
                note=note,
            )

        elif investment_action == "increase":
            contract = get_existing_contract(
                db=db,
                contract_id=contract_id,
                product_id=product.id,
                asset_id=asset.id,
            )

            if isinstance(contract, tuple):
                return contract

        else:
            return False, "Ungültige Investment-Aktion."

        movement = WalletMovement(
            from_wallet_id=from_wallet.id,
            to_wallet_id=platform_wallet.id,
            asset_id=asset.id,
            contract_id=contract.id,
            date=booking_date,
            movement_type="Investition",
            amount=amount,
            closes_contract=False,
            note=note,
        )

        db.add(movement)

        if contract.status == "Wartend":
            activate_contract(db, contract, booking_date)

        db.commit()

        return True, "Investition gespeichert."

    except Exception as error:
        db.rollback()
        return False, str(error)

    finally:
        db.close()


def get_existing_contract(db, contract_id, product_id, asset_id):
    if not contract_id:
        return False, "Bitte wähle ein bestehendes Investment aus."

    contract = db.get(Contract, contract_id)

    if not contract:
        return False, "Investment wurde nicht gefunden."

    if contract.status != "Aktiv":
        return False, "Nur aktive Investments können erhöht werden."

    if contract.product_id != product_id:
        return False, "Investment gehört nicht zum gewählten Produkt."

    if contract.asset_id != asset_id:
        return False, "Investment besitzt nicht das Asset der Quellwallet."

    return contract


def get_or_create_platform_wallet(db, product, asset):
    platform_wallet = (
        db.query(Wallet)
        .filter(Wallet.wallet_type == "Plattform")
        .filter(Wallet.platform_id == product.platform_id)
        .filter(Wallet.asset_id == asset.id)
        .first()
    )

    if platform_wallet:
        if not platform_wallet.active:
            platform_wallet.active = True
            db.flush()

        return platform_wallet

    wallet_name = f"{product.platform.name} {asset.symbol}"

    platform_wallet = Wallet(
        name=wallet_name,
        wallet_type="Plattform",
        asset_id=asset.id,
        platform_id=product.platform_id,
        description="Automatisch durch Investition angelegt.",
        active=True,
    )

    db.add(platform_wallet)
    db.flush()

    return platform_wallet