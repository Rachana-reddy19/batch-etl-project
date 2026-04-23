from src.quality.data_quality import validate_data

from src.utils.logger import get_logger
logger = get_logger()


print("SCRIPT STARTED")
logger.info("Logger initialized")
import pandas as pd

# 1. Read data
orders = pd.read_csv("data/raw/orders.csv")
customers = pd.read_csv("data/raw/customers.csv")
products = pd.read_csv("data/raw/products.csv")

# 2. Join data
df = orders.merge(customers, on="customer_id")
df = df.merge(products, on="product_id")

# 3. Business logic
df["total_price"] = df["quantity"] * df["price"]

# 4. Show result
print(df)

# 5. Save output
df.to_csv("data/processed/output.csv", index=False)
validate_data(df)
print("ETL Completed Successfully")