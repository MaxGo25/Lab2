year_born = int(input("Enter the year you were born: "))
month_born = int(input("Enter the month you were born (1-12): "))

year_date = int(input("Enter the current year: "))
month_date = int(input("Enter the current month (1-12): "))

age = year_date - year_born
if month_date < month_born:
    age -= 1
print(f"You are {age} years old.")