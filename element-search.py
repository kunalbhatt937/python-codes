numbers = [12, 45, 23, 67, 34, 89]

search = int(input("Enter number to search: "))

found = False

for i in range(6):
    if numbers[i] == search:
        print("Number found at position", i + 1)
        found = True
        break

if found == False:
    print("Number not found")