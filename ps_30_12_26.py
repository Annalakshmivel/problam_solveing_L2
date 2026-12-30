#1.fibonacci sequence.
n = int(input("Enter N: "))
k = int(input("Enter K: "))
a = 1
b = 1
for i in range(n):
    if i >= k:
        print(a, end=" ")
    c = a + b
    a = b
    b = c

#2.Fizz, Buzz and FizzBuzz

n = int(input("Enter a number: "));
if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)

#3.Calculate the electricity bill

units = int(input("Enter electricity units: "));
if units <= 100:
    bill = units * 8
elif units <= 300:
    bill = (100 * 8) + ((units - 100) * 12)
else:
    bill = (100 * 8) + (200 * 12) + ((units - 300) * 15)
print("Total Bill =", bill)

#4.All the integers between a nad b in reverse orter.

a = int(input("Enter a: "));
b = int(input("Enter b: "));
for i in range(b - 1, a, -1):
    print(i)
