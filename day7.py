def average (numbers):
    total = 0

    for n in numbers:
        total += n
    return total / len(numbers)

grad =[]

for i in range(3):
    list = float(input("enter your note:"))
    grad.append(list)

print(f"averaga is: {average(grad): .1f}")