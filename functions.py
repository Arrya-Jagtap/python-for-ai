# Function practice here pass means the function doesn not return anything.
def greet():
    print("Hello all")
    pass

greet()

# Function to take temperature as input and give output
def check_weather(temperature):
    if temperature >30:
        print("Its hot")
    else:
        print("Nice weather!!!")

check_weather(40)
check_weather(10)

def greet(last_name, first_name= "Ashish"):
    print(f"Hello {first_name} {last_name}")

greet("Arrya", "Jagtap")
greet(last_name = "Jagtap", first_name = "Arrya")
greet("Jagtap")

# Return sum
def sum(a,b):
    return a+b

print(sum(2,3))

def simple_function():
    numbers = [1, 2, 3, 4, 5]
    first_no = numbers[0]
    last_no = numbers[-1]
    return first_no,last_no

f, l = simple_function()