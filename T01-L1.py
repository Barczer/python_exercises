import copy

class Order:
    @staticmethod
    def UtworzZamowienie(order_id, customer_email, product, quantity, unit_price, status, created_at):
        return {
            'order_id' : order_id,
            'customer_email' : customer_email,
            'product' : product,
            'quantity' : quantity,
            'unit_price' : unit_price,
            'status' : status,
            'created_at' : created_at
        }


dane = [
    {'order_id' : 1001, 'customer_email' : 'anna@example.com', 'product' : 'klawiatura', 'quantity' : 2, 'unit_price' : 149.99, 'status' : 'done', 'created_at' : '2026-12-01T10:30:00'},
    {'order_id' : 1002, 'customer_email' : 'anna.dasaa@example.com', 'product' : 'mysz', 'quantity' : 10, 'unit_price' : 15.99, 'status' : 'done', 'created_at' : '2026-12-02T10:30:00'},
    {'order_id' : 1003, 'customer_email' : 'marcin@example.com', 'product' : 'monitor', 'quantity' : 5, 'unit_price' : 900.99, 'status' : 'pending', 'created_at' : '2026-12-03T10:30:00'},
    {'order_id' : 1004, 'customer_email' : 'robert@example.com', 'product' : 'klawiatura', 'quantity' : 2, 'unit_price' : 149.99, 'status' : 'done', 'created_at' : '2026-12-01T10:30:00'}
]

dane_alias = dane
dane_copy = dane.copy()
dane_deepcopy = copy.deepcopy(dane)

dane.append(
    Order.UtworzZamowienie(
        order_id='1005',
        customer_email='marcin@example.',
        product='klawiatura',
        quantity=2,
        unit_price=149.99,
        status='done',
        created_at='2026-12-10T10:30:00'
    )
)

dane[0] = Order.UtworzZamowienie(
        order_id='1005',
        customer_email='marcin@example.',
        product='klawiatura',
        quantity=2,
        unit_price=149.99,
        status='done',
        created_at='2026-12-10T10:30:00'
    )

dane[1]['order_id'] = 1009


print(f"Dane: {dane}")
print(f"Dane alias: {dane_alias}")
print(f"Dane copy: {dane_copy}")
print(f"Dane deepcopy: {dane_deepcopy}")
