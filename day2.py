name = input("enter yore name: ")
age_txt=input("your age: ")
age = int(age_txt)
print("basic form")
print("name", name)
print("age", age)

print("using str*")
print("you are " + name + " and you are " + str(age) + " yearsold" )

print("using f-string")

print(f"hello {name}, you are {age} years old")
print(f"in 5 years you will be {age + 5}")