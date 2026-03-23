import pandas as pd
import os
base_dir = os.path.dirname(os.path.abspath(__file__))
raw_path = os.path.join(os.path.join(base_dir,'..','data/raw'))
processed_path = os.path.join(os.path.join(base_dir,'..','data/processed'))

df = pd.read_csv(f'{raw_path}/hotel_bookings.csv')
df['check_in'] = pd.to_datetime(df['check_in'])
df['check_out'] = pd.to_datetime(df['check_out'])
df['nights'] = (df['check_out'] - df['check_in']).dt.days
df['revenue_per_guest'] = (df['total_price'] / df['num_guests']).round(2)

df.to_csv(f'{processed_path}/hotel_booking_clean.csv', index= False)