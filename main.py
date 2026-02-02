from conn import connect_hanadb, table_exists


def create_inventory_predictions(cursor):
    cursor.execute("""
        CREATE COLUMN TABLE INVENTORY_PREDICTIONS (
            "INDEX" INTEGER NOT NULL,
            "DATE" DATE NOT NULL,
            STORE_ID INTEGER NOT NULL,
            ITEM_ID INTEGER NOT NULL,
            CURRENT_INVENTORY INTEGER NOT NULL,
            SOLD_INVENTORY INTEGER NOT NULL,
            PREDICTED_INVENTORY INTEGER NOT NULL,
            CONSTRAINT PK_INV PRIMARY KEY (STORE_ID, ITEM_ID, "DATE"),
            CONSTRAINT UQ_INV_IDX UNIQUE ("INDEX")
        )
    """)


def create_product_master(cursor):
    cursor.execute("""
        CREATE COLUMN TABLE PRODUCT_MASTER_NAME (
            ITEM INTEGER NOT NULL,
            COLOR NVARCHAR(40),
            COLLECTION NVARCHAR(60),
            STYLE NVARCHAR(60),
            SEASON NVARCHAR(30),
            DEMOGRAPHIC NVARCHAR(30),
            FIT NVARCHAR(40),
            MATERIAL NVARCHAR(60),
            PRODUCT_NAME NVARCHAR(255),
            PRODUCT_SKU NVARCHAR(32),
            CONSTRAINT PK_PM PRIMARY KEY (ITEM),
            CONSTRAINT UQ_SKU UNIQUE (PRODUCT_SKU)
        )
    """)


def create_store_location_names(cursor):
    cursor.execute("""
        CREATE COLUMN TABLE STORE_LOCATION_NAMES (
            STORE INTEGER NOT NULL,
            LATITUDE DECIMAL(9,6),
            LONGITUDE DECIMAL(9,6),
            STATE NVARCHAR(60),
            COUNTRY NVARCHAR(60),
            STORE_NAMES NVARCHAR(120),
            STORE_PD_ID NVARCHAR(40),
            CONSTRAINT PK_STORE PRIMARY KEY (STORE),
            CONSTRAINT UQ_PD UNIQUE (STORE_PD_ID)
        )
    """)


def create_train_sales(cursor):
    cursor.execute("""
        CREATE COLUMN TABLE TRAIN_SALES (
            "DATE" DATE NOT NULL,
            STORE INTEGER NOT NULL,
            ITEM INTEGER NOT NULL,
            SALES INTEGER NOT NULL,
            CONSTRAINT PK_SALES PRIMARY KEY (STORE, ITEM, "DATE")
        )
    """)


def main():
    conn = connect_hanadb()
    if not conn:
        return

    cursor = conn.cursor()

    tables = [
        ("INVENTORY_PREDICTIONS", create_inventory_predictions),
        ("PRODUCT_MASTER_NAME", create_product_master),
        ("STORE_LOCATION_NAMES", create_store_location_names),
        ("TRAIN_SALES", create_train_sales)
    ]

    for name, func in tables:
        if not table_exists(cursor, name):
            func(cursor)
            print(f"Created {name}")
        else:
            print(f"{name} already exists")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    main()
