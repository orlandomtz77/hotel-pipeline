SELECT
hotel_name,
room_type,
COUNT(booking_id) as total_reservations,
SUM(total_price) as total_revenue,
AVG(nights) as avg_nights,
SUM(CASE WHEN is_cancelled = 'Yes' THEN 1 ELSE 0 END) AS cancellations
FROM {{ ref('fct_bookings') }}
GROUP BY hotel_name,room_type
