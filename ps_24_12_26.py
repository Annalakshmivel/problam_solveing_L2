#1. FizzBuzz
n = int(input())
if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)



#2. Great Number Check
n = int(input())
a = n // 10
b = n % 10
c = a + b    
d = a * b   
if c + d == n:
    print("Great")
else:
    print("no")


#3. Accumulation Challenge
initial = int(input())   
increase = int(input())  
days = int(input())      

total = 0                
current = initial        

for i in range(days):
    total = total + current       
    current = current + increase   

print(total)


#Fibonacci
n = int(input())
if n == 0:
    print(0)
else:
    a = 1
    b = 1
    c = ""                     
    for i in range(n):
        c = c + str(a) + " "  
        d = a + b
        a = b
        b = d
        
    print(c.strip())            
