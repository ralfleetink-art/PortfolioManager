from database.database import SessionLocal
from database.models import Platform, Partner, Product


def create_platform(name, website=None, description=None):
    db = SessionLocal()
    item = Platform(name=name, website=website, description=description)
    db.add(item)
    db.commit()
    db.close()


def list_platforms():
    db = SessionLocal()
    items = db.query(Platform).order_by(Platform.name).all()
    db.close()
    return items


def create_partner(platform_id, name, contact=None, description=None):
    db = SessionLocal()
    item = Partner(
        platform_id=platform_id,
        name=name,
        contact=contact,
        description=description,
    )
    db.add(item)
    db.commit()
    db.close()


def list_partners():
    db = SessionLocal()
    items = db.query(Partner).order_by(Partner.name).all()
    db.close()
    return items


def create_product(platform_id, partner_id, name, contract_type, yield_type, description=None):
    db = SessionLocal()
    item = Product(
        platform_id=platform_id,
        partner_id=partner_id if partner_id else None,
        name=name,
        contract_type=contract_type,
        yield_type=yield_type,
        description=description,
    )
    db.add(item)
    db.commit()
    db.close()


def list_products():
    db = SessionLocal()
    items = db.query(Product).order_by(Product.name).all()
    db.close()
    return items