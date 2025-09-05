import requests
import json

def send_ping():
    url = "http://127.0.0.1:8000/ping"
    
    # Bug: Wrong content-type header
    headers = {
        "Content-Type": "text/plain"  # Should be "application/json"
    }
    
    data = {
        "data": "ping"
    }
    
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data))
        if response.status_code == 200:
            print(f"Server response: {response.json()}")
        else:
            print(f"Error: {response.status_code}, {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    send_ping()
