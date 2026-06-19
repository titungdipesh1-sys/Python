print("Welcome to the marks calculator!")
i=0
total_marks=0
subject=int(input("Enter how many subjects do you have: "))
while i<subject:
    marks=int(input("Enter your marks: "))
    total_marks=total_marks+marks
    i=i+1
    print("The total marks is: ",total_marks)
    if (total_marks >=90):
        print("Grade A+")
    elif (total_marks >=80):
        print("Grade A")
    elif (total_marks >=70):
        print("Grade B+")
    elif (total_marks >=60):
        print("Grade B")
    elif (total_marks >=50):
        print("Grade C")
    elif (total_marks >=40):
        print("Grade D")
    else:
        print("Grade F")
