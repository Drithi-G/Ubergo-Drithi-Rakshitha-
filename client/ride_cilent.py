import requests
import json

class RideBookingClient:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
    
    def book_ride(self, source_location: str, dest_location: str, user_id: str):
        """Book a ride"""
        url = f"{self.base_url}/api/v1/book-ride"
        payload = {
            "source_location": source_location,
            "dest_location": dest_location,
            "user_id": user_id
        }
        
        try:
            # BUG: Still missing timeout - same as original client
            response = requests.post(url, json=payload)
            
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"Server returned status {response.status_code}", "details": response.text}
                
        except requests.exceptions.RequestException as e:
            return {"error": f"Request failed: {str(e)}"}
    
    def get_all_rides(self):
        """Get all rides"""
        url = f"{self.base_url}/api/v1/rides"
        
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"Server returned status {response.status_code}"}
        except requests.exceptions.RequestException as e:
            return {"error": f"Request failed: {str(e)}"}
    
    def get_ride_status(self, ride_id: str):
        """Get status of specific ride"""
        url = f"{self.base_url}/api/v1/ride/{ride_id}"
        
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"Server returned status {response.status_code}"}
        except requests.exceptions.RequestException as e:
            return {"error": f"Request failed: {str(e)}"}
    
    def test_connection(self):
        """Test if server is running"""
        try:
            response = requests.get(f"{self.base_url}/")
            return response.status_code == 200
        except:
            return False

def main():
    client = RideBookingClient()
    
    print("🚖 Testing Mini-Uber Ride Booking Client...")
    
    # Test server connection
    if not client.test_connection():
        print("❌ Server is not running! Please start the server first.")
        return
    
    print("✅ Server is running!")
    
    # Test ride booking
    print("\n📱 Booking a ride...")
    ride_result = client.book_ride(
        source_location="123 Main St, Downtown",
        dest_location="456 Oak Ave, Uptown", 
        user_id="user123"
    )
    print(f"🎯 Booking Result: {json.dumps(ride_result, indent=2)}")
    
    # Test getting all rides
    print("\n📋 Getting all rides...")
    all_rides = client.get_all_rides()
    print(f"📊 All Rides: {json.dumps(all_rides, indent=2)}")

if __name__ == "__main__":
    main()