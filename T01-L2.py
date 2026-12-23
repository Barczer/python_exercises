dane = [
    {'order_id' : 1001, 'customer_email' : 'anna@example.com', 'product' : 'klawiatura', 'quantity' : 2, 'unit_price' : 149.99, 'status' : 'done', 'created_at' : '2026-12-01T10:30:00'},
    {'order_id' : 1002, 'customer_email' : 'anna.dasaa@example.com', 'product' : 'mysz', 'quantity' : 10, 'unit_price' : 15.99, 'status' : 'done', 'created_at' : '2026-12-02T10:30:00'},
    {'order_id' : 1003, 'customer_email' : 'marcin@example.com', 'product' : 'monitor', 'quantity' : 5, 'unit_price' : 900.99, 'status' : 'pending', 'created_at' : '2026-12-03T10:30:00'},
    {'order_id' : 1004, 'customer_email' : 'robert@example.com', 'product' : 'klawiatura', 'quantity' : 2, 'unit_price' : 149.99, 'status' : 'done', 'created_at' : '2026-12-01T10:30:00'}
]


zamowienia = [x['order_id'] for x in dane if x['status'] == 'done' and x['quantity']*x['unit_price'] > 100]
print(zamowienia)

for index, value in enumerate(dane):
    print(index, value['order_id'], value['status'])

orders_id = [x['order_id'] for x in dane]
product = [x['product'] for x in dane]

for order_id, product in zip(orders_id, product):
    print(order_id, product)