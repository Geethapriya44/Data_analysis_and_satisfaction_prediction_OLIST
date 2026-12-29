import os
import pandas as pd

# ---------------- CONFIG ----------------
DATA_DIR = "."   # folder containing your CSV files
OUTPUT = "olist_master_table.csv"

def load(name):
    """Load a CSV if it exists, else return None. utf-8-sig removes the BOM
    (the translation file has a hidden BOM in its first column name)."""
    path = os.path.join(DATA_DIR, name)
    if not os.path.exists(path):
        print(f"[missing] {name}")
        return None
    df = pd.read_csv(path, encoding="utf-8-sig")
    df.columns = df.columns.str.strip()
    print(f"[loaded ] {name}: {df.shape}")
    return df

# ---------------- LOAD ----------------
orders      = load("olist_orders_dataset.csv")
reviews     = load("olist_order_reviews_dataset.csv")
products    = load("olist_products_dataset.csv")
translation = load("product_category_name_translation.csv")
sellers     = load("olist_sellers_dataset.csv")

# Optional files (the bridge + extras)
items     = load("olist_order_items_dataset.csv")
customers = load("olist_customers_dataset.csv")
payments  = load("olist_order_payments_dataset.csv")

# ---------------- STEP 1: products + English category names ----------------
products = products.merge(translation, on="product_category_name", how="left")

# ---------------- STEP 2: orders + reviews (key: order_id) ----------------
# Some orders have more than one review, so keep only the latest review per order
reviews = (reviews.sort_values("review_answer_timestamp")
                  .drop_duplicates("order_id", keep="last"))
master = orders.merge(reviews, on="order_id", how="left")

# ---------------- STEP 3: customers (key: customer_id) ----------------
if customers is not None:
    master = master.merge(customers, on="customer_id", how="left")

# ---------------- STEP 4: payments (key: order_id) ----------------
if payments is not None:
    # One order can have several payments, so aggregate to one row per order
    pay = payments.groupby("order_id").agg(
        payment_type=("payment_type", lambda x: ", ".join(sorted(set(x)))),
        payment_installments=("payment_installments", "max"),
        payment_value=("payment_value", "sum"),
    ).reset_index()
    master = master.merge(pay, on="order_id", how="left")

# ---------------- STEP 5: order_items + products + sellers ----------------
if items is not None:
    # order_items is the bridge: order_id, product_id, seller_id
    master = items.merge(master, on="order_id", how="left")
    master = master.merge(products, on="product_id", how="left")
    master = master.merge(sellers, on="seller_id", how="left",
                          suffixes=("", "_seller"))
    print("\nFull master table built (one row per order item).")
else:
    print("\nWARNING: order_items file not found. Products and sellers could NOT "
          "be linked to orders. Saving separate tables for them.")
    products.to_csv(os.path.join(DATA_DIR, "products_with_english_names.csv"), index=False)
    sellers.to_csv(os.path.join(DATA_DIR, "sellers_clean.csv"), index=False)

# ---------------- SAVE ----------------
master.to_csv(os.path.join(DATA_DIR, OUTPUT), index=False)
print(f"\nSaved {OUTPUT} -> shape: {master.shape}")
print(master.head())
print("\nColumns:", list(master.columns))

