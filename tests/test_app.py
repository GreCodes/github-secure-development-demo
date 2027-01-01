from app.app import get_customers


def test_get_customers():
    customers = get_customers("Alice")

    assert len(customers) == 1
    assert customers[0][1] == "Alice"
    
def test_customer_not_found():
    customers = get_customers("Charlie")

    assert len(customers) == 0