import psycopg2

import os
from dotenv import load_dotenv
load_dotenv()
# Database connection details
conn = psycopg2.connect(
    dbname="oceanquery",   # database you created
    user="postgres",       # default superuser unless you created another
    password=os.getenv("POSTGRES_PASSWORD"),  # the one you set during install
    host="localhost",
    port="5432"
)

cur = conn.cursor()

# Run a simple query
cur.execute("SELECT version();")
print("PostgreSQL version:", cur.fetchone())

# Close
cur.close()
conn.close()
