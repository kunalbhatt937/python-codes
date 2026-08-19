numbers = [10, 20, 30, 40, 50]

x = int(input("Enter element: "))

if x in numbers:
    print("Position:", numbers.index(x))
else:
    print("Element not found")