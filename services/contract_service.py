from sqlalchemy import distinct
from sqlalchemy.orm import joinedload

from database.database import SessionLocal
from database.models import Asset, Contract, Platform, Product


# -----------------------------------------------------------------------------
# Abfragen
# -----------------------------------------------------------------------------

def list_contracts(status="Aktiv", platform=None, asset=None):
    db = SessionLocal()

    query = (
        db.query(Contract)
        .join(Contract.product)
        .join(Contract.asset)
        .options(
            joinedload(Contract.product).joinedload(Product.platform),
            joinedload(Contract.product).joinedload(Product.partner),
            joinedload(Contract.asset),
        )
    )

    if status != "Alle":
        query = query.filter(Contract.status == status)

    if platform and platform != "Alle":
        query = query.join(Product.platform)
        query = query.filter(Platform.name == platform)

    if asset and asset != "Alle":
        query = query.filter(Asset.symbol == asset)

    contracts = (
        query
        .order_by(Contract.start_date.desc(), Contract.id.desc())
        .all()
    )

    result = [_contract_to_dict(contract) for contract in contracts]

    db.close()

    return result


def list_active_contracts(product_id=None, asset_id=None):
    db = SessionLocal()

    query = (
        db.query(Contract)
        .options(
            joinedload(Contract.product).joinedload(Product.platform),
            joinedload(Contract.product).joinedload(Product.partner),
            joinedload(Contract.asset),
        )
        .filter(Contract.status == "Aktiv")
    )

    if product_id:
        query = query.filter(Contract.product_id == product_id)

    if asset_id:
        query = query.filter(Contract.asset_id == asset_id)

    contracts = (
        query
        .order_by(Contract.start_date.desc())
        .all()
    )

    result = [_contract_to_dict(contract) for contract in contracts]

    db.close()

    return result


def get_contract(contract_id):
    db = SessionLocal()

    contract = (
        db.query(Contract)
        .options(
            joinedload(Contract.product).joinedload(Product.platform),
            joinedload(Contract.product).joinedload(Product.partner),
            joinedload(Contract.asset),
        )
        .filter(Contract.id == contract_id)
        .first()
    )

    if not contract:
        db.close()
        return None

    result = _contract_to_dict(contract)

    db.close()

    return result


def get_contract_filters():
    db = SessionLocal()

    platforms = (
        db.query(distinct(Platform.name))
        .join(Product, Product.platform_id == Platform.id)
        .join(Contract, Contract.product_id == Product.id)
        .order_by(Platform.name)
        .all()
    )

    assets = (
        db.query(distinct(Asset.symbol))
        .join(Contract, Contract.asset_id == Asset.id)
        .order_by(Asset.symbol)
        .all()
    )

    active_count = (
        db.query(Contract)
        .filter(Contract.status == "Aktiv")
        .count()
    )

    ended_count = (
        db.query(Contract)
        .filter(Contract.status == "Beendet")
        .count()
    )

    total_count = active_count + ended_count

    db.close()

    return {
        "platforms": [row[0] for row in platforms if row[0]],
        "assets": [row[0] for row in assets if row[0]],
        "status": {
            "Alle": total_count,
            "Aktiv": active_count,
            "Beendet": ended_count,
        },
    }


# -----------------------------------------------------------------------------
# Geschäftsoperationen
# -----------------------------------------------------------------------------

def get_next_contract_number(db):
    last_contract = (
        db.query(Contract)
        .order_by(Contract.id.desc())
        .first()
    )

    if not last_contract:
        return "C000001"

    return f"C{last_contract.id + 1:06d}"


def create_contract(db, product_id, asset_id, note=None):
    contract = Contract(
        number=get_next_contract_number(db),
        product_id=product_id,
        asset_id=asset_id,
        status="Wartend",
        note=note,
    )

    db.add(contract)
    db.flush()

    return contract


def activate_contract(db, contract, start_date):
    contract.status = "Aktiv"
    contract.start_date = start_date
    db.flush()

    return contract


# -----------------------------------------------------------------------------
# Hilfsfunktionen
# -----------------------------------------------------------------------------

def _contract_to_dict(contract):
    return {
        "id": contract.id,
        "number": contract.number,
        "product_id": contract.product_id,
        "product": contract.product.name if contract.product else "",
        "platform": (
            contract.product.platform.name
            if contract.product and contract.product.platform
            else ""
        ),
        "partner": (
            contract.product.partner.name
            if contract.product and contract.product.partner
            else ""
        ),
        "asset_id": contract.asset_id,
        "asset": contract.asset.symbol if contract.asset else "",
        "start_date": contract.start_date,
        "end_date": contract.end_date,
        "status": contract.status,
        "note": contract.note or "",
    }