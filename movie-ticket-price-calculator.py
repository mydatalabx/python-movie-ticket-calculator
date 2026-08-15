print("Welcome to the Movie Ticket Price Calculator")
customer_age = int(input("What is your age?: "))

if customer_age < 12:
    ticket_price = 8
elif customer_age <= 17:
    ticket_price = 10
elif customer_age <= 64:
    ticket_price = 15
else:
    ticket_price = 10

#Add Senior Discount
if customer_age >= 65:
    ticket_price = ticket_price - 5

#Add Student Discount
student_discount = input("Do you have a student ID?: ")
if student_discount == "yes":
    ticket_price = ticket_price - 2

#Print the final price
print(f"Your ticket is: {ticket_price}")



