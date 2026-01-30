import requests
from sqlalchemy.dialects.postgresql import insert
from models.customer import Customer

FLASK_URL = "http://mock-server:5000/api/customers"


def ingest_customers(db):
    page = 1
    limit = 10
    total_processed = 0

    while True:
        res = requests.get(FLASK_URL, params={"page": page, "limit": limit})
        data = res.json()["data"]

        if not data:
            break

        for c in data:
            stmt = insert(Customer).values(**c)
            stmt = stmt.on_conflict_do_update(
                index_elements=["customer_id"],
                set_=c
            )
            db.execute(stmt)

        db.commit()
        total_processed += len(data)
        page += 1

    return total_processed