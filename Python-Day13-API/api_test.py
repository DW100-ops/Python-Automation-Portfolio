import requests

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
users = response.json()

print("User Directory")
print("-" * 40)
for user in users:
    print(f"Name: {user['name']} | Email: {user['email']}")
