import pandas as pd
import re
from sqlalchemy import create_engine

#INPUT_FILE = "data/customer_orders.csv"
INPUT_FILE = "data/customer_orders_day2.csv"
df = pd.read_csv(INPUT_FILE)

print("=" * 50)
print("CUSTOMER ORDERS ETL")
print("=" * 50)

print(f"Total Records : {len(df)}")

print(df.head())

rejects = pd.DataFrame()

duplicates = df[df.duplicated(subset=["Order_ID"], keep="first")]

print("\nDuplicate Records")
print(duplicates)

rejects = pd.concat([rejects, duplicates])




email_pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

invalid_email = df[
    ~df["Email"].astype(str).str.match(email_pattern)
]

print("\nInvalid Emails")
print(invalid_email)

rejects = pd.concat([rejects, invalid_email])


invalid_date = df[
    pd.to_datetime(
        df["Order_Date"],
        errors="coerce"
    ).isna()
]

print("\nInvalid Dates")
print(invalid_date)

rejects = pd.concat([rejects, invalid_date])


null_category = df[
    (df["Product_Category"].isna()) |
    (df["Product_Category"]=="-")
]

print("\nNull Product Category")
print(null_category)

rejects = pd.concat([rejects, null_category])

qty = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)

invalid_qty = df[
    qty.isna() |
    (qty < 0)
]

print("\nInvalid Quantity")
print(invalid_qty)

rejects = pd.concat([rejects, invalid_qty])


price = pd.to_numeric(
    df["Unit_Price"],
    errors="coerce"
)

invalid_price = df[
    price.isna() |
    (price < 0)
]

print("\nInvalid Price")
print(invalid_price)

rejects = pd.concat([rejects, invalid_price])


missing_state = df[
    df["State"].isna()
]

print("\nMissing State")
print(missing_state)

rejects = pd.concat([rejects, missing_state])


long_names = df[
    df["Customer_Name"].str.len() > 30
]

print("\nLong Names")
print(long_names)

rejects = pd.concat([rejects, long_names])


rejects = rejects.drop_duplicates()

# rejects.to_csv(
#     "customer_orders_rejects.csv",
#     index=False
# )

rejects.to_csv(
    "customer_orders_rejectsday2.csv",
    index=False
)

#Original DataSet
print(df)


df_clean = df[
    ~df["Order_ID"].isin(
        rejects["Order_ID"]
    )
]

print(df_clean)

df_clean = df_clean.drop_duplicates(
    subset=["Order_ID"]
)

df_clean["Quantity"] = pd.to_numeric(
    df_clean["Quantity"]
)

df_clean["Unit_Price"] = pd.to_numeric(
    df_clean["Unit_Price"]
)


df_clean["Order_Amount"] = (
    df_clean["Quantity"]
    * df_clean["Unit_Price"]
)

def get_segment(amount):

    if amount >= 50000:
        return "Premium"

    elif amount >= 20000:
        return "Gold"

    elif amount >= 5000:
        return "Silver"

    else:
        return "Standard"

df_clean["Customer_Segment"] = (
    df_clean["Order_Amount"]
    .apply(get_segment)
)

# df_clean.to_csv(
#     "customer_orders_clean.csv",
#     index=False
# )
df_clean.to_csv(
    "customer_orders_cleanday2.csv",
    index=False
)

print(f"Total Cleaned Records : {len(df_clean)}")

engine = create_engine(
    "mysql+pymysql://root:root123@localhost/customer_order_DB"
)

# df_clean.to_sql(
#     "customer_orders",
#     con=engine,
#     if_exists="append",
#     index=False
# )

df_clean.to_sql(
    "customer_ordersday2",
    con=engine,
    if_exists="append",
    index=False
)