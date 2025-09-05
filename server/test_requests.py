import requests
import json

# Base URL of your API
BASE_URL = "http://localhost:8000"

def test_ping():
    """Test the ping endpoint"""
    print("🔍 Testing ping endpoint...")
    response = requests.get(f"{BASE_URL}/ping")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print("-" * 50)

def test_create_ride():
    """Test creating a new ride"""
    print("🚗 Testing ride creation...")
    
    ride_data = {
        "pickup_location": "123 Main Street, Downtown",
        "destination": "456 Oak Avenue, Uptown",
        "passenger_name": "John Doe",
        "phone_number": "+1234567890",
        "ride_type": "standard"
    }
    
    response = requests.post(
        f"{BASE_URL}/rides", 
        json=ride_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print("-" * 50)
    
    return response.json().get("ride_id") if response.status_code == 200 else None

def test_get_rides():
    """Test getting all rides"""
    print("📋 Testing get all rides...")
    response = requests.get(f"{BASE_URL}/rides")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print("-" * 50)

def test_get_specific_ride(ride_id):
    """Test getting a specific ride"""
    if not ride_id:
        print("❌ No ride ID to test with")
        return
        
    print(f"🔍 Testing get ride {ride_id}...")
    response = requests.get(f"{BASE_URL}/rides/{ride_id}")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print("-" * 50)

def test_update_ride_status(ride_id):
    """Test updating ride status"""
    if not ride_id:
        print("❌ No ride ID to test with")
        return
        
    print(f"🔄 Testing update ride {ride_id} status...")
    response = requests.put(f"{BASE_URL}/rides/{ride_id}/status?status=in_progress")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print("-" * 50)

if __name__ == "__main__":
    print("🧪 Starting API Tests...\n")
    
    # Test all endpoints
    test_ping()
    ride_id = test_create_ride()
    test_get_rides()
    test_get_specific_ride(ride_id)
    test_update_ride_status(ride_id)
    
    print("✅ All tests completed!")
    print("\nCheck your server terminal - you should see the 'We will store this data in Postgres now' messages!")