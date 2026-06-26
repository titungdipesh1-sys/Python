data_list =[
    {
        "name": "Dipesh",
        "email": "dipesh@gmail.com",
        "password": 1234
    }
]
input_password = int(input("Enter your password: "))
for dictionary in data_list:
    if dictionary["password"] == input_password:
        print("Login successful")
    else:
        print("Incorrect password please try again")