#BANK MANAGEMENT SYSTEM

import pymysql as mc
from datetime import datetime

# -------- connect to mysql ----------
con = mc.connect(
    user='root',
    password='admin123',  # your mysql password
    host='localhost',
    database='bankdatabase',
    
)

cur = con.cursor()

# -------- register function ----------
def register():
    name = input("enter your name: ")
    pin = input("set your pin: ")
    acc_type = input("account type (savings/current): ")

    cur.execute(
        "insert into users(name, pin, balance, acc_type) values(%s, %s, %s, %s)",
        (name, pin, 0, acc_type)
    )
    con.commit()

    cur.execute("select last_insert_id()")
    acc_no = cur.fetchone()[0]
    print(f"\n✅ registration successful! your account number: {acc_no}")

# -------- login function ----------
def login():
    acc = input("enter account number: ")
    pin = input("enter pin: ")

    cur.execute("select * from users where acc_no=%s and pin=%s", (acc, pin))
    data = cur.fetchone()

    if data:
        print("\n✅ login successful")
        user_menu(acc)
    else:
        print("❌ invalid account number or pin")

# -------- user menu ----------
def user_menu(acc_no):
    while True:
        print("\n===== user menu =====")
        print("1. view balance")
        print("2. credit amount")
        print("3. debit amount")
        print("4. view transactions")
        print("5. logout")

        choice = input("enter choice: ")

        if choice == "1":
            view_balance(acc_no)
        elif choice == "2":
            credit(acc_no)
        elif choice == "3":
            debit(acc_no)
        elif choice == "4":
            view_transactions(acc_no)
        elif choice == "5":
            break
        else:
            print("invalid choice!")

def view_balance(acc_no):
    cur.execute("select balance from users where acc_no=%s", (acc_no,))
    balance = cur.fetchone()[0]
    print(f"💰 your balance: {balance}")

def credit(acc_no):
    amt = int(input("enter amount to credit: "))
    cur.execute("update users set balance=balance+%s where acc_no=%s", (amt, acc_no))
    con.commit()
    log_transaction(acc_no, "credit", amt)
    print("✅ amount credited successfully")

def debit(acc_no):
    amt = int(input("enter amount to debit: "))
    cur.execute("select balance from users where acc_no=%s", (acc_no,))
    balance = cur.fetchone()[0]

    if amt <= balance:
        cur.execute("update users set balance=balance-%s where acc_no=%s", (amt, acc_no))
        con.commit()
        log_transaction(acc_no, "debit", amt)
        print("✅ amount debited successfully")
    else:
        print("❌ insufficient balance")

def view_transactions(acc_no):
    cur.execute("select action, amount, tdate from transactions where acc_no=%s", (acc_no,))
    print("\n--- transaction history ---")
    for t in cur.fetchall():
        print(f"{t[2]} | {t[0]} | {t[1]}")

def log_transaction(acc_no, action, amount):
    cur.execute(
        "insert into transactions(acc_no, action, amount) values(%s, %s, %s)",
        (acc_no, action, amount)
    )
    con.commit()

# -------- admin login ----------
def admin_login():
    aid = input("admin id: ")
    pwd = input("password: ")

    cur.execute("select * from admin1 where admin_id=%s and password=%s", (aid, pwd))
    if cur.fetchone():
        admin_menu()
    else:
        print("❌ invalid admin credentials")

def admin_menu():
    while True:
        print("\n===== admin menu =====")
        print("1. view all users")
        print("2. view user transactions")
        print("3. logout")

        choice = input("enter choice: ")

        if choice == "1":
            cur.execute("select acc_no, name, acc_type, balance from users")
            print("\n--- all users ---")
            for u in cur.fetchall():
                print(u)
        elif choice == "2":
            acc = input("enter account number: ")
            view_transactions(acc)
        elif choice == "3":
            break
        else:
            print("invalid choice!")

# -------- main menu ----------
while True:
    print("\n===== bank management system =====")
    print("1. register")
    print("2. user login")
    print("3. admin login")
    print("4. exit")

    choice = input("enter choice: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        admin_login()
    elif choice == "4":
        break
    else:
        print("invalid choice!")
