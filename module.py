#Module to pick random value
import random, datetime, os, math

number = random.randint(1,10)
choice = random.choice(["apple", "banana", "chickoo"])
print(number, choice)
print(datetime.date.today())
print(os.getcwd()) # current directory
print(math.sqrt(16))