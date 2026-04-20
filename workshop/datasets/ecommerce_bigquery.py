"""
Load the demo e-commerce dataset into BigQuery.

Creates dataset BIGQUERY_DATASET_ID (default: demo_ecommerce) with four tables:
  customers, products, orders, order_items

Run:
    uv run workshop/datasets/ecommerce_bigquery.py
"""

import os
from dotenv import load_dotenv
from google.cloud import bigquery

load_dotenv()

PROJECT_ID = os.environ["GCP_PROJECT_ID"]
DATASET_ID = os.getenv("BIGQUERY_DATASET_ID", "demo_ecommerce")

client = bigquery.Client(project=PROJECT_ID)
dataset_ref = f"{PROJECT_ID}.{DATASET_ID}"


def ensure_dataset() -> None:
    dataset = bigquery.Dataset(dataset_ref)
    dataset.location = "US"
    client.create_dataset(dataset, exists_ok=True)
    print(f"Dataset: {dataset_ref}")


SCHEMAS: dict[str, list[bigquery.SchemaField]] = {
    "customers": [
        bigquery.SchemaField("customer_id", "INT64", mode="REQUIRED", description="Unique identifier for the customer"),
        bigquery.SchemaField("customer_name", "STRING", description="Full name of the customer"),
        bigquery.SchemaField("email", "STRING", description="Customer's email address"),
        bigquery.SchemaField("created_at", "TIMESTAMP", description="Account creation timestamp"),
    ],
    "products": [
        bigquery.SchemaField("product_id", "INT64", mode="REQUIRED", description="Unique identifier for the product"),
        bigquery.SchemaField("product_name", "STRING", description="Name of the product"),
        bigquery.SchemaField("category", "STRING", description="Product category (e.g., Electronics, Clothing)"),
        bigquery.SchemaField("price", "NUMERIC", description="Product price in USD"),
    ],
    "orders": [
        bigquery.SchemaField("order_id", "INT64", mode="REQUIRED", description="Unique identifier for the order"),
        bigquery.SchemaField("customer_id", "INT64", description="Foreign key reference to customers table"),
        bigquery.SchemaField("order_date", "TIMESTAMP", description="Date and time the order was placed"),
        bigquery.SchemaField("total_amount", "NUMERIC", description="Total order amount in USD"),
    ],
    "order_items": [
        bigquery.SchemaField("order_item_id", "INT64", mode="REQUIRED", description="Unique identifier for the order line item"),
        bigquery.SchemaField("order_id", "INT64", description="Foreign key reference to orders table"),
        bigquery.SchemaField("product_id", "INT64", description="Foreign key reference to products table"),
        bigquery.SchemaField("quantity", "INT64", description="Quantity of the product ordered"),
        bigquery.SchemaField("price", "NUMERIC", description="Unit price at time of purchase in USD"),
    ],
}

ROWS: dict[str, list[dict]] = {
    "customers": [
        {"customer_id": 1, "customer_name": "Alice Johnson", "email": "alice@example.com", "created_at": "2023-01-15T10:00:00Z"},
        {"customer_id": 2, "customer_name": "Bob Smith", "email": "bob@example.com", "created_at": "2023-02-20T14:30:00Z"},
        {"customer_id": 3, "customer_name": "Carol White", "email": "carol@example.com", "created_at": "2023-03-05T09:15:00Z"},
        {"customer_id": 4, "customer_name": "David Brown", "email": "david@example.com", "created_at": "2023-04-12T11:45:00Z"},
        {"customer_id": 5, "customer_name": "Eva Martinez", "email": "eva@example.com", "created_at": "2023-05-01T08:00:00Z"},
    ],
    "products": [
        {"product_id": 1, "product_name": "Laptop Pro 15", "category": "Electronics", "price": "1299.99"},
        {"product_id": 2, "product_name": "Wireless Mouse", "category": "Electronics", "price": "29.99"},
        {"product_id": 3, "product_name": "Running Shoes", "category": "Clothing", "price": "89.99"},
        {"product_id": 4, "product_name": "Coffee Maker", "category": "Home & Kitchen", "price": "59.99"},
        {"product_id": 5, "product_name": "Python Programming Book", "category": "Books", "price": "39.99"},
        {"product_id": 6, "product_name": "Yoga Mat", "category": "Sports", "price": "24.99"},
        {"product_id": 7, "product_name": "Bluetooth Headphones", "category": "Electronics", "price": "149.99"},
        {"product_id": 8, "product_name": "Winter Jacket", "category": "Clothing", "price": "119.99"},
    ],
    "orders": [
        {"order_id": 1, "customer_id": 1, "order_date": "2024-01-10T12:00:00Z", "total_amount": "1329.98"},
        {"order_id": 2, "customer_id": 2, "order_date": "2024-01-15T14:00:00Z", "total_amount": "89.99"},
        {"order_id": 3, "customer_id": 1, "order_date": "2024-02-01T09:30:00Z", "total_amount": "149.99"},
        {"order_id": 4, "customer_id": 3, "order_date": "2024-02-10T16:00:00Z", "total_amount": "89.97"},
        {"order_id": 5, "customer_id": 4, "order_date": "2024-02-20T11:00:00Z", "total_amount": "59.99"},
        {"order_id": 6, "customer_id": 5, "order_date": "2024-03-01T10:00:00Z", "total_amount": "269.98"},
        {"order_id": 7, "customer_id": 2, "order_date": "2024-03-05T13:00:00Z", "total_amount": "39.99"},
        {"order_id": 8, "customer_id": 3, "order_date": "2024-03-15T15:30:00Z", "total_amount": "149.99"},
    ],
    "order_items": [
        {"order_item_id": 1, "order_id": 1, "product_id": 1, "quantity": 1, "price": "1299.99"},
        {"order_item_id": 2, "order_id": 1, "product_id": 2, "quantity": 1, "price": "29.99"},
        {"order_item_id": 3, "order_id": 2, "product_id": 3, "quantity": 1, "price": "89.99"},
        {"order_item_id": 4, "order_id": 3, "product_id": 7, "quantity": 1, "price": "149.99"},
        {"order_item_id": 5, "order_id": 4, "product_id": 6, "quantity": 2, "price": "24.99"},
        {"order_item_id": 6, "order_id": 4, "product_id": 5, "quantity": 1, "price": "39.99"},
        {"order_item_id": 7, "order_id": 5, "product_id": 4, "quantity": 1, "price": "59.99"},
        {"order_item_id": 8, "order_id": 6, "product_id": 7, "quantity": 1, "price": "149.99"},
        {"order_item_id": 9, "order_id": 6, "product_id": 8, "quantity": 1, "price": "119.99"},
        {"order_item_id": 10, "order_id": 7, "product_id": 5, "quantity": 1, "price": "39.99"},
        {"order_item_id": 11, "order_id": 8, "product_id": 7, "quantity": 1, "price": "149.99"},
    ],
}


def create_table(table_name: str) -> None:
    table_id = f"{dataset_ref}.{table_name}"
    table = bigquery.Table(table_id, schema=SCHEMAS[table_name])
    client.create_table(table, exists_ok=True)
    print(f"  Table: {table_name}")


def load_rows(table_name: str) -> None:
    table_id = f"{dataset_ref}.{table_name}"
    errors = client.insert_rows_json(table_id, ROWS[table_name])
    if errors:
        raise RuntimeError(f"Insert errors for {table_name}: {errors}")
    print(f"  Loaded {len(ROWS[table_name])} rows into {table_name}")


if __name__ == "__main__":
    print("Creating dataset...")
    ensure_dataset()

    print("\nCreating tables...")
    for name in SCHEMAS:
        create_table(name)

    print("\nLoading rows...")
    for name in ROWS:
        load_rows(name)

    print(f"\nDone. Dataset {DATASET_ID} ready in project {PROJECT_ID}.")
