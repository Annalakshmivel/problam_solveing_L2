#1.Print all odd number between a and b
a = int(input("Enter a: "))
b = int(input("Enter b: "))

for i in range(a + 1, b):
    if i % 2 != 0:
        print(i, end=" ")

#2.Print only even numbers in the first terms of a Fibonacci sequence
n = int(input("Enter n: "))

a = 1
b = 1

for i in range(n):
    if a % 2 == 0:
        print(a, end=" ")
    
    c = a + b
    a = b
    b = c


#3.print the first 10 multiples of 7 using a while loop
i = 1 
while i <= 10:
    print(7 *i)
    i = i + 1


#4.Display the season based on the month number 
month = int(input("Enter month number (1-12): "))

if 3 <= month <= 5:
    print("Summer")
elif 6 <= month <= 9:
    print("Monsoon")
elif 10 <= month <= 11:
    print("Winter")
elif month in (12, 1, 2):
    print("Cool Season")
else:
    print("Invalid month")