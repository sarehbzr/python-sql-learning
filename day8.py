person = { "name": "sara", "age": 25, "city": "tehran", "grade":[19, 18,20,10]}

for key in person:
    print(key, ":", person[key])

total = 0
for n in person["grade"]:
    total += n
ave = total / len (person["grade"])

print(f"your note is: {ave : .1f}")
       