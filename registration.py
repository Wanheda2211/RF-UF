import sqlite3

def init_db():
    conn = sqlite3.connect('raffle_system.db')
    cursor = conn.cursor()
    # Table for the "One" (The User)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    ''')
    # Table for the "Many" (The Tickets)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Tickets (
            ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner_id INTEGER,
            is_paid INTEGER DEFAULT 0, -- 0 = Pending, 1 = Verified
            payment_reference TEXT,
            FOREIGN KEY (owner_id) REFERENCES Users (user_id)
        )
    ''')
    conn.commit()
    conn.close()

def register_user():
    init_db()
    conn = sqlite3.connect('raffle_system.db')
    cursor = conn.cursor()

    print("\n--- New Raffle Registration ---")
    f_name = input("First Name: ").strip()
    l_name = input("Last Name: ").strip()
    email = input("Email: ").strip()
    
    try:
        count = int(input("How many tickets (1-4)? "))
        if not (1 <= count <= 4):
            print("Error: Limit is 4 tickets per person.")
            return
    except ValueError:
        print("Error: Please enter a number.")
        return

    try:
        # 1. Create the User Record
        cursor.execute("INSERT INTO Users (first_name, last_name, email) VALUES (?, ?, ?)", 
                       (f_name, l_name, email))
        user_id = cursor.lastrowid

        # 2. Create the Ticket Records (Linked via user_id)
        for _ in range(count):
            cursor.execute("INSERT INTO Tickets (owner_id, is_paid, payment_reference) VALUES (?, 0, ?)", 
                           (user_id, email))
        
        conn.commit()
        print(f"\n✅ SUCCESS! {f_name}, your {count} tickets are reserved. NOTE: reserved tickets will not be active until payment is confirmed.")
        print(f"👉 ACTION REQUIRED: Pay Rxx and use '{email}' as your reference.")

    except sqlite3.IntegrityError:
        print(f"\n❌ ERROR: The email '{email}' is already registered.")
    finally:
        conn.close()

if __name__ == "__main__":
    register_user()