print("MOURYA - PYTHON FUNCTION ASSIGNMENT")
print("-----------------------------------")
from datetime import datetime
def age_calculator():
    birth_year = int(input("Enter your birth year: "))

    current_year = datetime.now().year
    age = current_year - birth_year

    print("Current age:", age)
    print("Age in months:", age * 12)
    print("Age in days:", age * 365)
    print("Age in hours:", age * 365 * 24)
    print("Age in minutes:", age * 365 * 24 * 60)
    print("Years until 100:", 100 - age)
def bill_splitter():
    total = float(input("Enter total bill amount: "))
    people = int(input("Enter number of people: "))
    tax_percent = float(input("Enter tax percentage: "))
    tip_percent = float(input("Enter tip percentage: "))

    tax = total * tax_percent / 100
    after_tax = total + tax
    tip = after_tax * tip_percent / 100
    final_total = after_tax + tip
    per_person = final_total / people

    print("\n=== BILL BREAKDOWN ===")
    print(f"Subtotal: ₹{total:.2f}")
    print(f"Tax: ₹{tax:.2f}")
    print(f"After tax: ₹{after_tax:.2f}")
    print(f"Tip: ₹{tip:.2f}")
    print(f"Total: ₹{final_total:.2f}")
    print(f"Per person: ₹{per_person:.2f}")
def grade_calculator():
    marks = []

    for i in range(1, 6):
        m = float(input(f"Enter marks for subject {i}: "))
        marks.append(m)

    total = sum(marks)
    percentage = total / 5

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    if all(m >= 40 for m in marks):
        result = "PASS"
    else:
        result = "FAIL"

    print("\nTotal Marks:", total, "/ 500")
    print("Percentage:", percentage)
    print("Grade:", grade)
    print("Result:", result)
def bio_card():
    name = "Mourya"
    age = 20
    course = "Python Programming"
    college = "Your College"
    email = "yourmail@gmail.com"

    print("╔════════════════════════════════╗")
    print("║       STUDENT BIO CARD         ║")
    print("╠════════════════════════════════╣")
    print(f"║ Name    : {name:<20}║")
    print(f"║ Age     : {age} years{'':<13}║")
    print(f"║ Course  : {course:<20}║")
    print(f"║ College : {college:<20}║")
    print(f"║ Email   : {email:<20}║")
    print("╚════════════════════════════════╝")
def calculator():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        print("\nResults:")
        print(f"{a} + {b} = {a+b}")
        print(f"{a} - {b} = {a-b}")
        print(f"{a} * {b} = {a*b}")
        print(f"{a} / {b} = {a/b:.2f}")
        print(f"{a} % {b} = {a%b}")
        print(f"{a} ^ {b} = {a**b}")

    except:
        print("Invalid input")
def string_manipulator():
    text = input("Enter a sentence: ")

    words = text.split()

    print("\nOriginal:", text)
    print("Characters (with spaces):", len(text))
    print("Characters (without spaces):", len(text.replace(" ", "")))
    print("Words:", len(words))
    print("UPPERCASE:", text.upper())
    print("lowercase:", text.lower())
    print("Title Case:", text.title())

    if len(words) > 0:
        print("First word:", words[0])
        print("Last word:", words[-1])

    print("Reversed:", text[::-1])        


while True:
    print("""
===== PYTHON ASSIGNMENT MENU =====
1 - Personal Bio
2 - Calculator
3 - String Manipulator 
4 - Age Calculator   
5 - Bill Splitter
6 - Grade Calculator      
0 - Exit
""")

    choice = int(input("Enter choice: "))

    if choice == 1:
        bio_card()

    elif choice == 2:
        calculator()

    elif choice == 3:
        string_manipulator()

    elif choice == 4:
        age_calculator()

    elif choice == 5:
        bill_splitter()

    elif choice == 6:
        grade_calculator()

    elif choice == 0:
        print("Program ended")
        break

    else:
        print("Invalid choice")