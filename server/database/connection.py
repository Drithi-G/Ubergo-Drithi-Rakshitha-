class DatabaseConnection:
    def __init__(self):
        self.connected = False
    
    def connect(self):
        try:
            print("Attempting to connect to PostgreSQL...")
            # BUG: This will always fail but we'll catch it
            raise Exception("Database connection not configured")
            self.connected = True
        except Exception as e:
            print(f"Database connection failed: {e}")
            print("Using fallback mode...")
            self.connected = False
    
    def store_ride_data(self, ride_data):
        if self.connected:
            print("Storing in PostgreSQL database...")
            return True
        else:
            print("We will store this data in Postgres now")
            print(f"Ride data: {ride_data}")
            return False