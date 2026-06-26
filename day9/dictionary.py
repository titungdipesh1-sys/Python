data_list =[
    {
        "name": "Dipesh",
        "email": "dipesh@gmail.com",
        "status": "active",
        "password": 1234
    },
    {
        "name": "Ramesh",
        "email": "ramesh@gmail.com",
        "status": "inactive",
        "password": 5678
    },
    {
        "name": "Suresh",
        "email": "suresh@gmail.com",
        "status": "user not available",
        "password": 9012
    }
]
input_password = int(input("Enter your password: "))
for dictionary in data_list:
    # for key, value in dictionary.items():
    if key == "status" and value == "active":
        print ("User is active")
        # break
    if dictionary["password"] == input_password:
        print("Login Successful")
        # break
    else:
        print("Incorrect password please try again")