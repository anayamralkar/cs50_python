num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

total = 0
    
for i in range(min(num1, num2), max(num1, num2) + 1):
    total += i

print("The sum is:", total)

