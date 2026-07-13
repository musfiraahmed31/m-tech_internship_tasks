total = 0
while True:
    num = float(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    total += num
print("Sum of all numbers entered:", total)
