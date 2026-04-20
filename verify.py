import sqlite3

def verify_payment():
    conn = sqlite3.connect('raffle_system.db')
    cursor = conn.cursor()

    print("\n--- Admin: Verify Payment ---")
    ref_email = input("Enter the user's email (reference) to activate: ").strip()

    # Update all tickets where the reference matches the email
    cursor.execute("UPDATE Tickets SET is_paid = 1 WHERE payment_reference = ?", (ref_email,))
    
    if cursor.rowcount > 0:
        conn.commit()
        print(f"✅ SUCCESS: {cursor.rowcount} tickets for {ref_email} are now ACTIVE.")
    else:
        print(f"❌ ERROR: No pending tickets found for {ref_email}.")

    conn.close()

if __name__ == "__main__":
    verify_payment()