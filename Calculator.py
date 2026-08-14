x=input("Hello user,welcome to the calculator made by Vishvesh Nagar ,what is the math problem today just type it in and I will solve it for you: ")
print("Heyy i found it ",eval(x))
while True:
    y=input("Do you want to solve another problem? (yes/no): ")
    if y.lower() == "yes":
        x=input("Please type in the next math problem: ")
        print("Heyy i found it ",eval(x))
    else:
        print("Thank you for using the math solver. Goodbye!")
        break

