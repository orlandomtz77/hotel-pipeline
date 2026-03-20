import pandas as pd
import random
from faker import Faker
import os
from datetime import timedelta

fake = Faker()

booking_id = []
for i in range(1,1501):
    booking_id.append(f'BK-{i:04d}')
check_in = [fake.date_between(start_date='-1y',end_date='now') for _ in range(1500)]
check_out = [fecha + timedelta(days=random.randint(1,14)) for fecha in check_in]
rooms = {'Junior':173.60,
        'Master': 200.90,
        'Standard': 129.50
        }
def get_room_type():
    return random.choice(list(rooms.keys()))
room_type = [get_room_type() for _ in range(1500)]
def get_room_price(room_type):
    return rooms[room_type]

price_per_night = [get_room_price(room_type[i]) for i in range(1500)]
nights = [(check_out[i] - check_in[i]).days for i in range(1500)]
total_price = [price_per_night[i]*nights[i] for i in range(1500)]



hotels = {
    'HT-01':'Miami',
    'HT-02': 'Cancun',
    'HT-03': 'Dubai',
    'HT-04': 'Los Angeles',
    'HT-05': 'Punta Cana'
}

def get_hotel_id():
    return random.choice(list(hotels.keys()))
hotel_id = [get_hotel_id() for _ in range(1500)]

def get_hotel_name(hotel_id):
    return hotels[hotel_id]
hotel_name = [get_hotel_name(hotel_id[i]) for i in range(1500)]

datos = {
    'booking_id':booking_id,
    'guest_name':[fake.name() for _ in range(1500)],
    'check_in':check_in,
    'check_out':check_out,
    'room_type':room_type,
    'num_guests':[random.randint(1,4) for _ in range(1500)],
    'price_per_night':price_per_night,
    'total_price':total_price,
    'booking_source':[random.choice(['Web','Direct','Phone','Travel Agency']) for _ in range(1500)],
    'hotel_id': hotel_id,
    'hotel_name': hotel_name,
    'is_cancelled':[random.choice(['Yes','No']) for _ in range(1500)]

}

df = pd.DataFrame(datos)
curent_dir = os.path.dirname(os.path.abspath(__file__))
config_dir = os.path.join(curent_dir,'..','data/raw')
normalized_path = os.path.normpath(config_dir)
df.to_csv(f'{normalized_path}/hotel_bookings.csv',index=False)