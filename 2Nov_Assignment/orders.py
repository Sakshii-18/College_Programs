orders = [
    {
        'id': 101,
        'customer': 'Asha',
        'status': 'DELIVERED',
        'items': [('keyboard', 2, 1499.0), ('mouse', 1, 599.0)]
    },
    {
        'id': 102,
        'customer': 'Ravi',
        'status': 'CANCELLED',
        'items': [('monitor', 1, 10999.0)]
    },
    {
        'id': 103,
        'customer': 'Asha',
        'status': 'DELIVERED',
        'items': [('cable', 5, 199.0)]
    },
    {
        'id': 104,
        'customer': 'Meera',
        'status': 'SHIPPED',
        'items': [('keyboard', 1, 1499.0), ('monitor', 1, 10999.0)]
    },
    {
        'id': 105,
        'customer': 'Ravi',
        'status': 'DELIVERED',
        'items': [('mouse', 3, 599.0)]
    }
]


def analyse(orders):

    revenue = {}
    product_sales = {}
    customer_status = {}

    for order in orders:

        customer = order['customer']
        status = order['status']

        # A. Customer Revenue
        if status != 'CANCELLED':

            if customer not in revenue:
                revenue[customer] = 0

            for item in order['items']:
                product, quantity, price = item

                revenue[customer] += quantity * price

                # B. Top Selling Products
                if product not in product_sales:
                    product_sales[product] = 0

                product_sales[product] += quantity

        # C. Fully Delivered Customers
        if customer not in customer_status:
            customer_status[customer] = True

        if status != 'DELIVERED':
            customer_status[customer] = False

    top_products = sorted(
        product_sales.items(),
        key=lambda x: (-x[1], x[0])
    )[:2]

    fully_delivered = sorted(
        [customer for customer in customer_status if customer_status[customer]]
    )

    return {
        'revenue': revenue,
        'top_products': top_products,
        'fully_delivered': fully_delivered
    }


result = analyse(orders)
print(result)