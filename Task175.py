num = int(input("Enter a four-digit number: "))
a = num // 1000
b = (num // 100) % 10
c = (num // 10) % 10
d = num % 10
sum_12 = a + b
sum_34 = c + d
if sum_12 == sum_34:
    print("True")
else:
    print("False")
