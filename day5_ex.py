def bmi(w, h_m):
    return w / (h_m**2)

BMI= bmi(62, 1.61)
print(BMI)
if BMI < 18 :
    print("you are mordani")
elif BMI < 25 :
    print("khubi")

else:
    print("chaghi")    
          
