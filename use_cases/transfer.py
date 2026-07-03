from database.database import SessionLocal


def execute(*args, **kwargs):
    db = SessionLocal()

    try:
        db.commit()
        return True, "Noch nicht implementiert."

    except Exception as error:
        db.rollback()
        return False, str(error)

    finally:
        db.close()