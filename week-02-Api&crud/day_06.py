# GET Method
import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    print("User Details:")
    print("ID:", data["id"])
    print("Name:", data["name"])
    print("Email:", data["email"])
    print("Phone:", data["phone"])

else:
    print("Failed to fetch data")

#--------------------------------------------------------------#
#POST Method#
import requests

url = "https://jsonplaceholder.typicode.com/users"

new_user = {
    "name": "Sai Teja",
    "username": "saiteja123",
    "email": "saiteja@gmail.com",
    "phone": "9876543210",
    "website": "saiteja.com"
}

response = requests.post(url, json=new_user)

print("Status Code:", response.status_code)
print("Created User:")
print(response.json())

#------------------------------------------------------------------------#
#PUT Method
import requests

url = "https://jsonplaceholder.typicode.com/users/1"

updated_user = {
    "id": 1,
    "name": "Sai Teja",
    "username": "saiteja",
    "email": "saiteja@gmail.com",
    "phone": "9999999999",
    "website": "example.com"
}

response = requests.put(url, json=updated_user)

print("Status Code:", response.status_code)
print("Updated User:")
print(response.json())

#---------------------------------------------------------------------#
#PATCH Method
import requests

url = "https://jsonplaceholder.typicode.com/users/1"

updated_data = {
    "name": "Sai Teja",
    "email": "newemail@gmail.com"
}

response = requests.patch(url, json=updated_data)

print("Status Code:", response.status_code)
print("Updated Details:")
print(response.json())

#-------------------------------------------------------------------------------------#
# DELETE Method
import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.delete(url)

print("Status Code:", response.status_code)

if response.status_code == 200:
    print("User deleted successfully")
else:
    print("Deletion failed")