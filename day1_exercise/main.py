import day1_exercise.utils as utils
import requests

print(utils.cal.add(5, 3)) #8
print(utils.cal.substract(5, 3)) #2
print(utils.cal.multiply(5, 3)) #15
print(utils.cal.divide(5, 3)) #1.666666666666666
print("---------------------")
print(utils.mat.factorial(5)) #120
print(utils.mat.fibonacci(10)) #55
print("---------------------")
r = requests.get("https://jsonplaceholder.typicode.com/todos/1")

print(r.status_code) #200
print(r.json())