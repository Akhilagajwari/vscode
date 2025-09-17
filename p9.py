number = int(input("Enter a number: "))
sum = 0

for digit in str(number):
    sum += int(digit)

print(f"The sum of the digits is: {sum}")
