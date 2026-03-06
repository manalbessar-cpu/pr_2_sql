from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg://postgres:2004@localhost:5432/superstore_db")

try:
    with engine.connect() as conn:
        print(" connexion ok ")
except Exception as e:
    print("erreur :", e)