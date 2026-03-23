import pandas as pd
import os
import psycopg2
from psycopg2.extras import execute_values
base_dir = os.path.dirname(os.path.abspath(__file__))
processed_path = os.path.join(os.path.join(base_dir,'..','data/processed'))
df = pd.read_csv(f'{processed_path}/hotel_booking_clean.csv')
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="hotel_booking",
    user="hotel_user",
    password="hotel1234"
)

cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS bookings_facts(
booking_id VARCHAR,
guest_name VARCHAR,
check_in DATE,
check_out DATE,
room_type VARCHAR,
num_guests INTEGER,
price_per_night NUMERIC,
total_price NUMERIC,
booking_source VARCHAR,
hotel_id VARCHAR,
hotel_name VARCHAR,
is_cancelled VARCHAR,
nights INTEGER,
revenue_per_guest NUMERIC
) 
""")
data = [tuple(row) for row in df.to_numpy() ]
insert_query = """
INSERT INTO bookings_facts (
    booking_id,
    guest_name,
    check_in,
    check_out,
    room_type,
    num_guests,
    price_per_night,
    total_price,
    booking_source,
    hotel_id,
    hotel_name,
    is_cancelled,
    nights,
    revenue_per_guest
) VALUES %s

"""
execute_values(cur,insert_query,data)
conn.commit()
cur.close()
conn.close()