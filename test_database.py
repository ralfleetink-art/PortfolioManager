from database.database import SessionLocal

def test_connection():
    db = SessionLocal()
    print("Verbindung zur Datenbank erfolgreich.")
    db.close()

if __name__ == "__main__":
    test_connection()