
def resultt_bmi(weight, higth):
   bmi = weight / (higth*higth)
   return bmi

weight = float(input("what is your weight: " ))
higth = float(input("what is your higth:" ))

bmi = resultt_bmi (weight, higth)
print (f"Your BMI is: {bmi}")

if bmi < 19.1:
   print(f"you are underweight")
elif bmi >= 19.2 and bmi <= 25.8:
   print(f"You are Normal weight")
elif bmi >=25.9 and bmi <= 27.3:
   print(f"You are a little bit Overweight")
elif bmi >= 27.4 and bmi <= 32.3:
   print(f"You are overweigth")
elif bmi > 32.4:
   print (f" You are very overweight")
