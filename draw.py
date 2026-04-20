import sqlite3
import random

def pick_winner():
    conn = sqlite3.connect('raffle_system.db')
    cursor = conn.cursor()

    # The JOIN links the ticket to the name, and the WHERE ensures they paid
    query = """
        SELECT Tickets.ticket_id, Users.first_name, Users.last_name, Users.email
        FROM Tickets
        JOIN Users ON Tickets.owner_id = Users.user_id
        WHERE Tickets.is_paid = 1
    """
    
    cursor.execute(query)
    paid_entries = cursor.fetchall()

    if not paid_entries:
        print("\n⚠️ NO ENTRIES FOUND: Ensure users are registered and verified as paid.")
        return

    # Randomly select one tuple from the list of paid entries
    winning_row = random.choice(paid_entries)

    print("\n" + "="*40)
    print("🎉 WE HAVE A WINNER! 🎉")
    print("="*40)
    print(f"TICKET NUMBER: #{winning_row[0]}")
    print(f"NAME:          {winning_row[1]} {winning_row[2]}")
    print(f"EMAIL:         {winning_row[3]}")
    print("="*40 + "\n")

    conn.close()

if __name__ == "__main__":
    input("Press Enter to draw the winner...")
    pick_winner()