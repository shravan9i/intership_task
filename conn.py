import os
from dotenv import load_dotenv
from hdbcli import dbapi

load_dotenv()

HANA_HOST = os.getenv("HANA_HOST")
HANA_PORT = int(os.getenv("HANA_PORT"))
HANA_USER = os.getenv("HANA_USER")
HANA_PASS = os.getenv("HANA_PASS")


def connect_hanadb():
    try:
        conn = dbapi.connect(
            address=HANA_HOST,
            port=HANA_PORT,
            user=HANA_USER,
            password=HANA_PASS,
            encrypt=True,
            sslValidateCertificate=False
        )
        print("Connected to SAP HANA")
        return conn
    except Exception as e:
        print("Connection failed:", e)
        return None


def table_exists(cursor, table_name):
    cursor.execute("""
        SELECT 1 FROM TABLES
        WHERE SCHEMA_NAME = CURRENT_SCHEMA
        AND TABLE_NAME = ?
    """, (table_name,))
    return cursor.fetchone() is not None
