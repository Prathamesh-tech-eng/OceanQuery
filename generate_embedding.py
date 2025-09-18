from sentence_transformers import SentenceTransformer
import chromadb
import psycopg2
import os
from dotenv import load_dotenv
load_dotenv()
# Initialize ChromaDB
client = chromadb.Client()
collection = client.create_collection("argo_embeddings")

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to PostgreSQL
conn = psycopg2.connect(
    f"host=localhost dbname=oceanquery user=postgres password={os.getenv('POSTGRES_PASSWORD')}"
)
cur = conn.cursor()

# Fetch data from PostgreSQL
cur.execute("SELECT latitude, longitude, temperature, salinity, time FROM argo_data;")
rows = cur.fetchall()

try:

    documents = []
    metadatas = []
    ids = []

    for i, row in enumerate(rows):
        lat, lon, temp, sal, time = row
        text = f"Argo float profile at latitude {lat}, longitude {lon}, temperature {temp}, salinity {sal}, time {time}"
        documents.append(text)
        metadatas.append({"latitude": lat, "longitude": lon, "time": str(time)})  # Ensure time is a string
        ids.append(f"profile_{i}")

    # Generate embeddings
    embeddings = model.encode(documents)

    # Add to ChromaDB
    collection.add(
        embeddings=embeddings.tolist(),
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )

    print("Embeddings stored in ChromaDB")

    conn.commit()
except Exception as e:
    print(f"An error occurred: {e}")
    conn.rollback()  # Rollback in case of error
finally:
    if cur:
        cur.close()
    if conn:
        conn.close()