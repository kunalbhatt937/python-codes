numbers = [12, 7, 18, 25, 30, 41, 52]

even = []
odd = []

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("Original List:", numbers)
print("Even List:", even)
print("Odd List:", odd)