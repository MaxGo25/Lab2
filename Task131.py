month = input("Enter month: ")
if month == "February":
    print("February has 28 or 29 days in it.")
else:
    month_31 = ["January", "March", "May", "July", "August", "October", "December"]
    month_30 = ["April", "June", "September", "November"]
    if month in month_31:
        print(f"{month} has 31 days in it.")        
    elif month in month_30:
        print(f"{month} has 30 days in it.")    
    else:
        print("Invalid month name.")