import sqlite3

# Connect to the database (the file will be created if it does not exist)
conn = sqlite3.connect("cars.db")

# Cursor to execute SQL commands
cur = conn.cursor()

# Make sure the TBCars table exists
cur.execute("""
    CREATE TABLE IF NOT EXISTS TBCars (
        id    INTEGER PRIMARY KEY,
        brand TEXT,
        model TEXT,
        price INTEGER
    )
""")
conn.commit()


# ========== CRUD FUNCTIONS ==========

def create_car():
    print("\n=== CREATE (add new car) ===")
    car_id = int(input("Enter car ID              : "))
    brand  = input("Enter brand               : ")
    model  = input("Enter model               : ")
    price  = int(input("Enter price (integer)     : "))

    cur.execute("""
        INSERT INTO TBCars (id, brand, model, price)
        VALUES (?, ?, ?, ?)
    """, (car_id, brand, model, price))

    conn.commit()
    print(">> Car data inserted successfully.\n")


def read_cars():
    print("\n=== READ (show all cars) ===")
    cur.execute("SELECT id, brand, model, price FROM TBCars")
    rows = cur.fetchall()

    if not rows:
        print("No car data yet.\n")
        return

    for r in rows:
        print(f"ID: {r[0]}, Brand: {r[1]}, Model: {r[2]}, Price: {r[3]}")
    print()  # blank line


def update_car():
    print("\n=== UPDATE (edit car data) ===")
    car_id = int(input("Enter the car ID to update: "))

    # Check if ID exists
    cur.execute("SELECT id, brand, model, price FROM TBCars WHERE id = ?", (car_id,))
    row = cur.fetchone()
    if row is None:
        print(">> ID not found.\n")
        return

    print(f"Current data: ID={row[0]}, Brand={row[1]}, Model={row[2]}, Price={row[3]}")

    new_brand = input("New brand  (leave empty to keep): ")
    new_model = input("New model  (leave empty to keep): ")
    new_price = input("New price  (leave empty to keep): ")

    # If input is empty, keep old values
    if new_brand == "":
        new_brand = row[1]
    if new_model == "":
        new_model = row[2]
    if new_price == "":
        new_price = row[3]
    else:
        new_price = int(new_price)

    cur.execute("""
        UPDATE TBCars
        SET brand = ?, model = ?, price = ?
        WHERE id = ?
    """, (new_brand, new_model, new_price, car_id))

    conn.commit()
    print(">> Car data updated successfully.\n")


def delete_car():
    print("\n=== DELETE (remove car) ===")
    car_id = int(input("Enter the car ID to delete: "))

    cur.execute("DELETE FROM TBCars WHERE id = ?", (car_id,))
    if cur.rowcount == 0:
        print(">> ID not found.\n")
    else:
        conn.commit()
        print(">> Car data deleted successfully.\n")


# ========== MAIN MENU ==========

def show_menu():
    print("===== TBCars CRUD MENU =====")
    print("1. Add new car      (CREATE)")
    print("2. Show all cars    (READ)")
    print("3. Edit car data    (UPDATE)")
    print("4. Delete car       (DELETE)")
    print("5. Exit")
    print("============================")


if __name__ == "__main__":
    while True:
        show_menu()
        choice = input("Choose menu (1-5): ")

        if choice == "1":
            create_car()
        elif choice == "2":
            read_cars()
        elif choice == "3":
            update_car()
        elif choice == "4":
            delete_car()
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Unknown choice, please try again.\n")

    # Close the connection when finished
    conn.close()
