import pandas as pd

print("Starting pipeline...")

url = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet"

df = pd.read_parquet(url)

df = df[
    ["VendorID", "tpep_pickup_datetime", "tpep_dropoff_datetime",
     "passenger_count", "trip_distance", "fare_amount", "total_amount"]
]

print(df.head())
print("Shape:", df.shape)