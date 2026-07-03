from sqlalchemy.orm import joinedload

from database.database import SessionLocal
from database.models import Contract


def list_contracts():
    db = SessionLocal()

    contracts = (
        db.query(Contract)
        .options(
            joinedload(Contract.product),
            joinedload(Contract.asset),
        )
        .order_by(Contract.id.desc())
        .all()
    )

    result = []

    for contract in contracts:
        result.append(_contract_to_dict(contract))

    db.close()
    return result


def list_active_contracts(product_id=None, asset_id=None):
    db = SessionLocal()

    query = (
        db.query(Contract)
        .options(
            joinedload(Contract.product),
            joinedload(Contract.asset),
        )
        .filter(Contract.status == "Aktiv")
    )

    if product_id:
        query = query.filter(Contract.product_id == product_id)

    if asset_id:
        query = query.filter(Contract.asset_id == asset_id)

    contracts = query.order_by(Contract.start_date.desc()).all()

    result = []

    for contract in contracts:
        result.append(_contract_to_dict(contract))

    db.close()
    return result


def get_contract(contract_id):
    db = SessionLocal()

    contract = (
        db.query(Contract)
        .options(
            joinedload(Contract.product),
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


def _contract_to_dict(contract):
    return {
        "id": contract.id,
        "number": contract.number,
        "product_id": contract.product_id,
        "product": contract.product.name if contract.product else "",
        "asset_id": contract.asset_id,
        "asset": contract.asset.symbol if contract.asset else "",
        "start_date": contract.start_date,
        "end_date": contract.end_date,
        "status": contract.status,
        "note": contract.note or "",
    }