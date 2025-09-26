import requests

BASE = "http://127.0.0.1:5000"

# 1) Add a user (POST)
print("=== POST /users ===")
user_data = {"username": "alice", "email": "alice@example.com", "age": 22}
response = requests.post(f"{BASE}/users", json=user_data)
print("Status Code:", response.status_code)
print("Response:", response.json())
print()

# 2) Get all users (GET)
print("=== GET /users ===")
response = requests.get(f"{BASE}/users")
print("Status Code:", response.status_code)
print("Response:", response.json())
print()

# 3) Get single user (GET)
print("=== GET /users/alice ===")
response = requests.get(f"{BASE}/users/alice")
print("Status Code:", response.status_code)
print("Response:", response.json())
print()

# 4) Update user (PUT)
print("=== PUT /users/alice ===")
update_data = {"email": "newalice@example.com", "age": 23}
response = requests.put(f"{BASE}/users/alice", json=update_data)
print("Status Code:", response.status_code)
print("Response:", response.json())
print()

# 5) Delete user (DELETE)
print("=== DELETE /users/alice ===")
response = requests.delete(f"{BASE}/users/alice")
print("Status Code:", response.status_code)
print("Response:", response.json())
print()

# 6) Confirm deletion (GET)
print("=== GET /users after DELETE ===")
response = requests.get(f"{BASE}/users")
print("Status Code:", response.status_code)
print("Response:", response.json())
