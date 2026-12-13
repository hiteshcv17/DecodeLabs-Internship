"""Minimal, idempotent Excel-to-SQLite importer for DecodeLabs Project 3."""

from pathlib import Path
import sqlite3
import openpyxl

EXCEL_PATH = Path("Dataset for Data Analytics.xlsx")
DB_PATH = Path("database/decodelabs.db")
SHEET_NAME = "Sheet1"

EXPECTED_HEADERS = [
    "OrderID",
    "Date",
    "CustomerID",
    "Product",
    "Quantity",
    "UnitPrice",
    "ShippingAddress",
    "PaymentMethod",
    "OrderStatus",
    "TrackingNumber",
    "ItemsInCart",
    "CouponCode",
    "ReferralSource",
    "TotalPrice",
]

DDL_STATEMENTS = """
DROP TABLE IF EXISTS orders;

CREATE TABLE orders (
    order_id         TEXT PRIMARY KEY,
    order_date       TEXT NOT NULL,
    customer_id      TEXT NOT NULL,
    product          TEXT NOT NULL,
    quantity         INTEGER NOT NULL,
    unit_price       REAL NOT NULL,
    shipping_address TEXT NOT NULL,
    payment_method   TEXT NOT NULL,
    order_status     TEXT NOT NULL,
    tracking_number  TEXT NOT NULL UNIQUE,
    items_in_cart    INTEGER NOT NULL,
    coupon_code      TEXT,
    referral_source  TEXT NOT NULL,
    total_price      REAL NOT NULL
);

CREATE INDEX idx_orders_date ON orders (order_date);
CREATE INDEX idx_orders_status ON orders (order_status);
CREATE INDEX idx_orders_product ON orders (product);
"""

INSERT_SQL = """
INSERT INTO orders (
    order_id, order_date, customer_id, product, quantity,
    unit_price, shipping_address, payment_method, order_status,
    tracking_number, items_in_cart, coupon_code, referral_source, total_price
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
"""


def clean_optional_text(value: object) -> str | None:
    """Return stripped text or None when the source cell is empty."""
    if value is None:
        return None
    text = str(value).strip()
    return text if text else None


def load_excel_rows(excel_path: Path) -> list[tuple]:
    """Read and normalize rows from the source Excel worksheet."""
    wb = openpyxl.load_workbook(excel_path, read_only=True, data_only=True)
    try:
        ws = wb[SHEET_NAME]
        row_iter = ws.iter_rows(values_only=True)
        headers = list(next(row_iter))
        if headers != EXPECTED_HEADERS:
            raise ValueError(f"Header mismatch: {headers!r}")

        records: list[tuple] = []
        for row in row_iter:
            if all(cell is None for cell in row):
                continue
            order_date = row[1].strftime("%Y-%m-%d")
            records.append((
                str(row[0]).strip(),
                order_date,
                str(row[2]).strip(),
                str(row[3]).strip(),
                int(row[4]),
                round(float(row[5]), 2),
                str(row[6]).strip(),
                str(row[7]).strip(),
                str(row[8]).strip(),
                str(row[9]).strip(),
                int(row[10]),
                clean_optional_text(row[11]),
                str(row[12]).strip(),
                round(float(row[13]), 2),
            ))
        return records
    finally:
        wb.close()


def main() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    records = load_excel_rows(EXCEL_PATH)

    with sqlite3.connect(DB_PATH) as conn:
        conn.executescript(DDL_STATEMENTS)
        conn.executemany(INSERT_SQL, records)
        conn.commit()
        count = conn.execute("SELECT COUNT(*) FROM orders;").fetchone()[0]

    print(f"Source rows read: {len(records)}")
    print(f"Database rows inserted into {DB_PATH}: {count}")


if __name__ == "__main__":
    main()
