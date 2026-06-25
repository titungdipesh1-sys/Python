data_list =[
    {
        "name": "John",
        "email": "john@example.com",
        "password": 1234
    }
]
input_password = 1234
for dictionary in data_list:
    if dictionary["password"] == input_password:
        print("Access granted")
    else:
        print("Access denied")