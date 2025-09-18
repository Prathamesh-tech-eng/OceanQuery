import xarray as xr
import psycopg2
import os
from dotenv import load_dotenv
load_dotenv()
# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    dbname="oceanquery",
    user="postgres",
    password=os.getenv("POSTGRES_PASSWORD")
)
cur = conn.cursor()

# Create table if not exists
cur.execute("""
    CREATE TABLE IF NOT EXISTS argo_data (
        id SERIAL PRIMARY KEY,
        latitude FLOAT,
        longitude FLOAT,
        temperature FLOAT,
        salinity FLOAT,
        time TIMESTAMP,
        geom GEOMETRY(POINT, 4326)
    );
""")
conn.commit()

# Open the NetCDF file
ds = xr.open_dataset("argo_data.nc")
print("Dataset loaded:")
print(ds)
