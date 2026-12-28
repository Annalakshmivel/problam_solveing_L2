#Fibonacci Sequence==>Question: Print the last 2 terms of the Fibonacci sequence.
n = int(input());
a = 0
b = 1
for i in range(n - 1):
    c = a + b
    a = b
    b = c
print(a, b)

#Cab Fare Calculation
t = input();
k = int(input());

if t == "P":
    cost = k * 30
elif t == "L":
    cost = k * 20
elif t == "O":
    cost = k * 15

tax = cost * 0.10
total = cost + tax
print(int(total))

#3. Bank Withdrawal
balance = int(input());

withdraw = int(input());

if withdraw <= balance:
    remaining = balance - withdraw
    print(remaining)
else:
    print("Insufficient Balance")

#4. Print Even Numbers in Reverse
a = int(input());
b = int(input());

for i in range(b, a - 1, -1):
    if i % 2 == 0:
        print(i)