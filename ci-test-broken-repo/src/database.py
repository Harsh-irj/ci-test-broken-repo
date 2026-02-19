def connect_db():
    print("Connecting to database...")
    return connection   

def fetch_users():
    conn = connect_db()
    return conn.query("SELECT * FROM users")
