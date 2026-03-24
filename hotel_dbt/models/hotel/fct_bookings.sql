SELECT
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
revenue_per_guest,
CASE
WHEN total_price > 1000 THEN 'Yes'
ELSE 'No'
END AS is_high_value
FROM {{ ref('stg_bookings') }}