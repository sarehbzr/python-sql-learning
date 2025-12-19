def avarage(numbers):
    total = 0
    for n in numbers:
        total=total + n
    return total / len(numbers)

numb =[1, 2, 3]
a= avarage(numb)
print("avarage is ", a) 

user_num=[]

for i in range(2):
    my_garade=float(input("enter your grad:"))
    user_num.append(my_garade)

print("the list is:",  user_num)
print("ave is:", avarage(user_num))