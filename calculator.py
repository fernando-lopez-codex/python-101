name = input("What is your name?: ")
number1 = float(input ("Enter First Number: "))
number2 = float(input ("Enter Second Number: "))

add = number1 + number2
subs = number1 - number2
mul = number1 * number2
div = number1/ number2
floor = number1 // number2

print(f"------- Results for {name} --------")
print(f"{number1} + {number2} = {add}")
print(f"{number1} - {number2} = {subs}")
print(f"{number1} * {number2} = {mul}")
print(f"{number1} / {number2} = {div}")
print(f"{number1} // {number2} = {floor}")