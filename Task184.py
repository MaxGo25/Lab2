n = int(input("Enter a length of chocolate bar: "))
m = int(input("Enter a width of chocolate bar: "))
k = int(input("Enter a number of pieces you want to break off: "))
if k < n * m and (k % n == 0 or k % m == 0):
    print("Yes")
else:
    print("No")