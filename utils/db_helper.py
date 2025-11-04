import sqlite3
from datetime import datetime

DB_PATH = "db/orders.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        po_number TEXT,
        supplier TEXT,
        item TEXT,
        quantity INTEGER,
        unit TEXT,
        unit_price REAL,
        total_price REAL,
        order_date TEXT,
        delivery_date TEXT,
        status TEXT,
        remarks TEXT
    )
    """)
    conn.commit()
    conn.close()


def add_order(
    po_number, supplier, item, quantity, unit, unit_price, delivery_date, remarks
):
    total = quantity * unit_price
    order_date = datetime.now().strftime("%Y-%m-%d")
    status = "Pending"
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO orders (po_number, supplier, item, quantity, unit, unit_price, total_price,
                            order_date, delivery_date, status, remarks)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
        (
            po_number,
            supplier,
            item,
            quantity,
            unit,
            unit_price,
            total,
            order_date,
            delivery_date,
            status,
            remarks,
        ),
    )
    conn.commit()
    conn.close()


def get_all_orders():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT * FROM orders ORDER BY order_date DESC")
    data = cur.fetchall()
    conn.close()
    return data


def update_status(order_id, new_status):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("UPDATE orders SET status = ? WHERE id = ?", (new_status, order_id))
    conn.commit()
    conn.close()
