from connect import get_connection
import csv

def insert_contact(username, phone):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO phonebook (username, phone) VALUES (%s, %s)",
        (username, phone)
    )
    conn.commit()
    cur.close()
    conn.close()


def insert_from_csv(filename):
    conn = get_connection()
    cur = conn.cursor()

    with open(filename, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            cur.execute(
                "INSERT INTO phonebook (username, phone) VALUES (%s, %s)",
                (row[0], row[1])
            )

    conn.commit()
    cur.close()
    conn.close()


def get_all():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM phonebook")
    for row in cur.fetchall():
        print(row)

    cur.close()
    conn.close()


def search_by_name(name):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM phonebook WHERE username ILIKE %s",
        (f"%{name}%",)
    )

    print(cur.fetchall())

    cur.close()
    conn.close()


def search_by_phone(prefix):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM phonebook WHERE phone LIKE %s",
        (f"{prefix}%",)
    )

    print(cur.fetchall())

    cur.close()
    conn.close()


def update_phone(username, new_phone):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE phonebook SET phone = %s WHERE username = %s",
        (new_phone, username)
    )

    conn.commit()
    cur.close()
    conn.close()


def delete_contact(identifier):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM phonebook WHERE username = %s OR phone = %s",
        (identifier, identifier)
    )

    conn.commit()
    cur.close()
    conn.close()



if __name__ == "__main__":
    while True:
        print("\n1.Add 2.Show 3.Search 4.Update 5.Delete 6.CSV 7.Exit")
        choice = input("Choose: ")

        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            insert_contact(name, phone)

        elif choice == "2":
            get_all()

        elif choice == "3":
            name = input("Search name: ")
            search_by_name(name)

        elif choice == "4":
            name = input("Name: ")
            phone = input("New phone: ")
            update_phone(name, phone)

        elif choice == "5":
            x = input("Enter name or phone: ")
            delete_contact(x)

        elif choice == "6":
            insert_from_csv("contacts.csv")

        elif choice == "7":
            break