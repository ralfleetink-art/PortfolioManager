from database.database import SessionLocal
from database.models import Product, Partner, Platform


def get_or_create_partner(db, name):
    if not name or not name.strip():
        return None

    name = name.strip()
    partner = db.query(Partner).filter(Partner.name == name).first()

    if partner:
        return partner

    partner = Partner(name=name)
    db.add(partner)
    db.flush()
    return partner


def get_or_create_platform(db, name):
    if not name or not name.strip():
        return None

    name = name.strip()
    platform = db.query(Platform).filter(Platform.name == name).first()

    if platform:
        return platform

    platform = Platform(name=name)
    db.add(platform)
    db.flush()
    return platform


def create_product(
    name,
    partner_name,
    platform_name,
    termination_parameter,
    yield_parameter,
    description=None,
):
    db = SessionLocal()

    try:
        clean_name = name.strip()

        existing = db.query(Product).filter(Product.name == clean_name).first()
        if existing:
            return False, "Ein Produkt mit diesem Namen existiert bereits."

        partner = get_or_create_partner(db, partner_name)
        platform = get_or_create_platform(db, platform_name)

        product = Product(
            name=clean_name,
            partner_id=partner.id if partner else None,
            platform_id=platform.id if platform else None,
            termination_parameter=termination_parameter,
            yield_parameter=yield_parameter,
            description=description,
            active="Ja",
        )

        db.add(product)
        db.commit()

        return True, "Produkt gespeichert."

    except Exception as error:
        db.rollback()
        return False, f"Fehler beim Speichern: {error}"

    finally:
        db.close()


def list_products():
    db = SessionLocal()

    products = db.query(Product).order_by(Product.name).all()

    result = []
    for product in products:
        result.append({
            "id": product.id,
            "name": product.name,
            "partner": product.partner.name if product.partner else "-",
            "platform": product.platform.name if product.platform else "-",
            "termination_parameter": product.termination_parameter,
            "yield_parameter": product.yield_parameter,
            "description": product.description,
            "active": product.active,
        })

    db.close()
    return result