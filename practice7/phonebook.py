import csv
from db import connect

def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS phonebook (
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    phone VARCHAR(20) NOT NULL UNIQUE
)
    """
    try:
        with connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)
        print("Db created")
    except Exception as error:
        print("Error",error)

def insert_from_csv():
    conn=connect()
    cur=conn.cursor()
    file=open("contacts.csv","r",encoding="utf-8")
    reader=csv.reader(file)
    next(reader)
    for row in reader:
        first_name=row[0]
        phone=row[1]
        cur.execute("INSERT INTO phonebook (first_name,phone) VALUES (%s,%s)",(first_name,phone))
    conn.commit()
    cur.close()
    conn.close()
    file.close()
    print("CSV inserted")

def insert_from_console():
    conn=connect()
    cur=conn.cursor()
    first_name=input("Enter name: ")
    phone=input("Enter phone: ")
    cur.execute("INSERT INTO phonebook (first_name,phone) VALUES (%s,%s)",(first_name,phone))
    conn.commit()
    cur.close()
    conn.close()
    print("Inserted")

def update_first_name():
    conn=connect()
    cur=conn.cursor()
    phone=input("Enter phone: ")
    new_name=input("Enter new name: ")
    cur.execute("UPDATE phonebook SET first_name=%s WHERE phone=%s",(new_name,phone))
    conn.commit()
    cur.close()
    conn.close()
    print("Updated name")

def update_phone():
    conn=connect()
    cur=conn.cursor()
    first_name=input("Enter name: ")
    new_phone=input("Enter new phone: ")
    cur.execute("UPDATE phonebook SET phone=%s WHERE first_name=%s",(new_phone,first_name))
    conn.commit()
    cur.close()
    conn.close()
    print("Updated phone")

def show_all():
    conn=connect()
    cur=conn.cursor()
    cur.execute("SELECT * FROM phonebook")
    rows=cur.fetchall()
    for r in rows:
        print(r)
    cur.close()
    conn.close()

def search_name():
    conn=connect()
    cur=conn.cursor()
    name=input("Enter name: ")
    cur.execute("SELECT * FROM phonebook WHERE first_name ILIKE %s",('%'+name+'%',))
    rows=cur.fetchall()
    for r in rows:
        print(r)
    cur.close()
    conn.close()

def search_prefix():
    conn=connect()
    cur=conn.cursor()
    prefix=input("Enter prefix: ")
    cur.execute("SELECT * FROM phonebook WHERE phone LIKE %s",(prefix+'%',))
    rows=cur.fetchall()
    for r in rows:
        print(r)
    cur.close()
    conn.close()

def delete_name():
    conn=connect()
    cur=conn.cursor()
    name=input("Enter name: ")
    cur.execute("DELETE FROM phonebook WHERE first_name=%s",(name,))
    conn.commit()
    cur.close()
    conn.close()
    print("Deleted")

def delete_phone():
    conn=connect()
    cur=conn.cursor()
    phone=input("Enter phone: ")
    cur.execute("DELETE FROM phonebook WHERE phone=%s",(phone,))
    conn.commit()
    cur.close()
    conn.close()
    print("Deleted")