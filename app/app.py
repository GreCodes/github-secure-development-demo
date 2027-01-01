import psycopg


def get_customers(name):
    conn = psycopg.connect()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM customers WHERE name = %s;",
        (name,)
    )

    customers = cursor.fetchall()

    cursor.close()
    conn.close()

    return customers


def get_customers_unsafe(name):
    conn = psycopg.connect()

    cursor = conn.cursor()

    query = "SELECT * FROM customers WHERE name = '" + name + "'"

    cursor.execute(query)

    customers = cursor.fetchall()

    cursor.close()
    conn.close()

    return customers


if __name__ == "__main__":
    customers = get_customers("Alice' OR '1'='1")

    if customers:
        for customer in customers:
            print(f"Name: {customer[1]}, Country: {customer[3]}")
    else:
        print("No customer found.")