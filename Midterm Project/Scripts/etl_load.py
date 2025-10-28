import sqlite3
import pandas as pd
import json
from datetime import datetime

# Paths 
chinook_path = "Raw Data/Chinook_Sqlite.sqlite"
csv_path = "Raw Data/customers_extra.csv"
json_path = "Raw Data/discounts.json"
output_db = "midterm_dw.db"

#Extract from Chinook
src_conn = sqlite3.connect(chinook_path)

customers = pd.read_sql( "SELECT CustomerId, FirstName, LastName, Country FROM Customer;",src_conn)

invoices = pd.read_sql(
"SELECT InvoiceId, CustomerId, Total, InvoiceDate FROM Invoice;", src_conn)

invoice_items = pd.read_sql( "SELECT InvoiceId, UnitPrice, Quantity, TrackId FROM InvoiceLine;", src_conn)

tracks = pd.read_sql("SELECT TrackId, Name, AlbumId FROM Track;",src_conn)

albums = pd.read_sql( "SELECT AlbumId, Title, ArtistId FROM Album;",src_conn)

artists = pd.read_sql("SELECT ArtistId, Name AS ArtistName FROM Artist;",src_conn)

# making the fact_sales table
fact_sales = (
    invoices.merge(invoice_items, on="InvoiceId")
    .merge(customers, on="CustomerId")
    .merge(tracks, on="TrackId")
    .merge(albums, on="AlbumId")
    .merge(artists, on="ArtistId"))

fact_sales["InvoiceDate"] = pd.to_datetime(fact_sales["InvoiceDate"])
fact_sales["Year"] = fact_sales["InvoiceDate"].dt.year

##

# Loading the extra sources 
customers_extra = pd.read_csv(csv_path)
with open(json_path, "r") as f:
    discounts = pd.json_normalize(json.load(f))

# integrating the discounts JSON file:

if 'product_id' in discounts.columns:
    discounts = discounts.rename(columns={'product_id': 'TrackId'})
if 'discount_rate' not in discounts.columns:
    discounts['discount_rate'] = 0.0

# merge discounts onto each sales line
fact_sales = fact_sales.merge(
    discounts[['TrackId', 'discount_rate']],
    on='TrackId',
    how='left')

# default missing discounts to 0
fact_sales['discount_rate'] = fact_sales['discount_rate'].fillna(0.0)

# compute per-line totals

fact_sales['LineTotal'] = fact_sales['UnitPrice'] * fact_sales['Quantity']

# apply discount to get LineTotalNet
fact_sales['LineTotalNet'] = fact_sales['LineTotal'] * (1 - fact_sales['discount_rate'])


#Transforming the data, and integrating
dim_customer = customers.merge(customers_extra, left_on="CustomerId", right_on="customer_id", how="left").drop(columns=["customer_id"])
dim_product = tracks.merge(albums, on="AlbumId").merge(artists, on="ArtistId")

dim_date = pd.DataFrame({
    "Date": pd.date_range(fact_sales["InvoiceDate"].min(), fact_sales["InvoiceDate"].max()),
})
dim_date["Year"] = dim_date["Date"].dt.year
dim_date["Month"] = dim_date["Date"].dt.month
dim_date["Day"] = dim_date["Date"].dt.day

# Load into destination 
dest_conn = sqlite3.connect(output_db)
dim_customer.to_sql("dim_customer", dest_conn, if_exists="replace", index=False)
dim_date.to_sql("dim_date", dest_conn, if_exists="replace", index=False)
fact_sales.to_sql("fact_sales", dest_conn, if_exists="replace", index=False)
dest_conn.close()

print("✅ ETL complete, everything worked. Created midterm_dw.db with dim_customer, dim_date, fact_sales.")
