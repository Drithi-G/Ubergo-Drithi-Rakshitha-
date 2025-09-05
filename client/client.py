import requests
import json

class MiniUberClient:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
    
    def ping_server(self, data="ping"):
        url = f"{self.base_url}/api/v1/ping"
        payload = {"data": data}
        
        try:
            # BUG: Missing timeout parameter - could hang indefinitely
            # Should be: response = requests.post(url, json=payload, timeout=10)
            response = requests.post(url, json=payload)
            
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
    client = MiniUberClient()
    
    print("Testing Mini-Uber Client...")
    
    # Test server connection
    if not client.test_connection():
        print("❌ Server is not running! Please start the server first.")
        return
    
    print("✅ Server is running!")
    
    # Test ping-pong
    print("\nSending ping to server...")
    result = client.ping_server("ping")
    print(f"Server response: {result}")

if __name__ == "__main__":
    main()