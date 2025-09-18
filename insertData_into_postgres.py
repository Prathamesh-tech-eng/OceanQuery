documents = []
ids = []
metadatas = []
import os
from dotenv import load_dotenv
load_dotenv()
# Import psycopg2 and connect to PostgreSQL
import psycopg2
conn = psycopg2.connect(
    dbname="oceanquery",
    user="postgres",
    password=os.getenv("POSTGRES_PASSWORD"),
    host="localhost",
    port="5432"
)
cur = conn.cursor()

# Example: Load dataset using xarray (adjust path and method as needed)
import xarray as xr
ds = xr.open_dataset("argo_data.nc")

for i in range(len(ds['time'])):
    lat = float(ds['latitude'].values[i])
    lon = float(ds['longitude'].values[i])
    temp = float(ds['temperature'].values[i])
    sal = float(ds['salinity'].values[i])
    time = str(ds['time'].values[i])

    # Insert into PostgreSQL
    sql = """
        INSERT INTO argo_data (latitude, longitude, temperature, salinity, time, geom)
        VALUES (%s, %s, %s, %s, %s, ST_SetSRID(ST_MakePoint(%s, %s), 4326))
    """
    cur.execute(sql, (lat, lon, temp, sal, time, lon, lat))

    # Create text description
    text = f"Argo float profile at latitude {lat}, longitude {lon}, temperature {temp}, salinity {sal}, time {time}"
    documents.append(text)
    ids.append(f"profile_{i}")
    metadatas.append({"latitude": lat, "longitude": lon, "time": time})

conn.commit()
print("Data inserted into PostgreSQL")
