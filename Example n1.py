Registered = input("Are you regidtered for exam:(yes/no):")
Tution_fee = input("Are the Tuition Paid Aready?:): (yes/no:")
if Registered =="Yes" and school_fee == "Yes":
print("You're Cleared")
elif Registered == "Yes" and school_fee == "No":
print("Not Allowed into the Exam")
else:
print("you pot allowed to come to school")




number = input("Enter the number of your Choice:")
if number > 0:
    print("the number is positive!")
elif number <0:
    print("the number is negative!")
else:
    print("the number is neutral")
