from sqlalchemy.orm import joinedload

from database.database import SessionLocal
from database.models import Partner, Platform, Product


def _clean(value):
    if value is None:
        return None
    value = value.strip()
    return value if value else None


def get_or_create_platform(db, name):
    name = _clean(name)
    if not name:
        return None

    platform = db.query(Platform).filter_by(name=name).first()
    if platform:
        return platform

    platform = Platform(name=name, active=True)
    db.add(platform)
    db.flush()
    return platform


def get_or_create_partner(db, name):
    name = _clean(name)
    if not name:
        return None

    partner = db.query(Partner).filter_by(name=name).first()
    if partner:
        return partner

    partner = Partner(name=name, active=True)
    db.add(partner)
    db.flush()
    return partner


def create_product(name, platform_name, partner_name, yield_parameter, termination_parameter, description):
    db = SessionLocal()
    try:
        name = _clean(name)

        existing = db.query(Product).filter(Product.name == name).first()
        if existing:
            return False, "Ein Produkt mit diesem Namen existiert bereits."

        platform = get_or_create_platform(db, platform_name)
        partner = get_or_create_partner(db, partner_name)

        product = Product(
            name=name,
            platform_id=platform.id if platform else None,
            partner_id=partner.id if partner else None,
            yield_parameter=_clean(yield_parameter),
            termination_parameter=_clean(termination_parameter),
            description=_clean(description),
            active=True,
        )

        db.add(product)
        db.commit()
        return True, "Produkt gespeichert."

    except Exception as error:
        db.rollback()
        return False, str(error)

    finally:
        db.close()


def update_product(product_id, name, platform_name, partner_name, yield_parameter, termination_parameter, description, active):
    db = SessionLocal()
    try:
        product = db.get(Product, product_id)

        if not product:
            return False, "Produkt wurde nicht gefunden."

        name = _clean(name)

        duplicate = (
            db.query(Product)
            .filter(Product.name == name)
            .filter(Product.id != product_id)
            .first()
        )

        if duplicate:
            return False, "Ein Produkt mit diesem Namen existiert bereits."

        platform = get_or_create_platform(db, platform_name)
        partner = get_or_create_partner(db, partner_name)

        product.name = name
        product.platform_id = platform.id if platform else None
        product.partner_id = partner.id if partner else None
        product.yield_parameter = _clean(yield_parameter)
        product.termination_parameter = _clean(termination_parameter)
        product.description = _clean(description)
        product.active = active

        db.commit()
        return True, "Produkt aktualisiert."

    except Exception as error:
        db.rollback()
        return False, str(error)

    finally:
        db.close()


def get_product(product_id):
    db = SessionLocal()

    product = (
        db.query(Product)
        .options(joinedload(Product.platform), joinedload(Product.partner))
        .filter(Product.id == product_id)
        .first()
    )

    if not product:
        db.close()
        return None

    result = {
        "id": product.id,
        "name": product.name,
        "platform": product.platform.name if product.platform else "",
        "partner": product.partner.name if product.partner else "",
        "yield_parameter": product.yield_parameter,
        "termination_parameter": product.termination_parameter,
        "description": product.description or "",
        "active": product.active,
    }

    db.close()
    return result


def list_products():
    db = SessionLocal()

    products = (
        db.query(Product)
        .options(joinedload(Product.platform), joinedload(Product.partner))
        .order_by(Product.name)
        .all()
    )

    result = []
    for product in products:
        result.append(
            {
                "id": product.id,
                "name": product.name,
                "platform": product.platform.name if product.platform else "",
                "partner": product.partner.name if product.partner else "",
                "yield_parameter": product.yield_parameter,
                "termination_parameter": product.termination_parameter,
                "description": product.description or "",
                "active": product.active,
            }
        )

    db.close()
    return result

def list_active_products():
    db = SessionLocal()

    products = (
        db.query(Product)
        .options(joinedload(Product.platform), joinedload(Product.partner))
        .filter(Product.active == True)
        .order_by(Product.name)
        .all()
    )

    result = []
    for product in products:
        result.append(
            {
                "id": product.id,
                "name": product.name,
                "platform": product.platform.name if product.platform else "",
                "partner": product.partner.name if product.partner else "",
            }
        )

    db.close()
    return result