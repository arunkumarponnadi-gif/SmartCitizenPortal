import requests
import time
import sys

BASE_URL = "http://127.0.0.1:5000/api/v1"

def run_tests():
    print("Testing Authentication API...")
    
    # 1. Register
    reg_response = requests.post(f"{BASE_URL}/auth/register", json={
        "email": "testuser_validation@example.com",
        "password": "SecurePassword123",
        "first_name": "Validation",
        "last_name": "User"
    })
    
    if reg_response.status_code == 201:
        print("[SUCCESS] Registration successful")
    elif reg_response.status_code == 409:
        print("[SUCCESS] User already registered (Skipping)")
    else:
        print("[FAILED] Registration failed:", reg_response.text)
        sys.exit(1)

    # 2. Login
    login_response = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "testuser_validation@example.com",
        "password": "SecurePassword123"
    })
    
    if login_response.status_code == 200:
        token = login_response.json().get("access_token")
        print("[SUCCESS] Login successful")
    else:
        print("[FAILED] Login failed:", login_response.text)
        sys.exit(1)
        
    headers = {"Authorization": f"Bearer {token}"}

    # 3. Test User API
    print("\nTesting User API...")
    profile_resp = requests.get(f"{BASE_URL}/auth/profile", headers=headers)
    if profile_resp.status_code == 200:
        print("[SUCCESS] Profile fetch successful")
    else:
        print("[FAILED] Profile fetch failed:", profile_resp.text)

    # 4. Test Complaint API
    print("\nTesting Complaint API...")
    complaint_resp = requests.post(f"{BASE_URL}/complaints/", data={
        "category": "Water Supply",
        "description": "No water since 2 days",
        "latitude": 12.0,
        "longitude": 77.0
    }, headers=headers)
    
    if complaint_resp.status_code == 201:
        print("[SUCCESS] Complaint created successfully")
    else:
        print("[FAILED] Complaint creation failed:", complaint_resp.text)
        
    # 5. List Complaints
    list_resp = requests.get(f"{BASE_URL}/complaints/", headers=headers)
    if list_resp.status_code == 200 and len(list_resp.json()) > 0:
        print("[SUCCESS] Complaint list fetched successfully")
    else:
        print("[FAILED] Complaint list fetch failed:", list_resp.text)

if __name__ == "__main__":
    # Give the server a second to start
    time.sleep(2)
    run_tests()
