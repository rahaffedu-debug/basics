#Python basics

#----- Output and Input -----

name = input("enter your name: ")
age = int(input("enter your age: "))

print("Welcome, ", name)
print("next year your age will be ", age + 1)
print(" ")

#----- Data Type-----

girlName= "rahaf"
number=3
print("Name data type", type(girlName))
print("number data type", type(number))
# but the age data type can be str too by using "3"
number="3"
print("number data type", type(number))
print(" ")

#----- Casting -----

#casting to int
numSTR= "10"
numINT= int(numSTR)
print(numINT, type(numINT))

#casting to string
ageINT=23
ageSTR=str(ageINT)
print(ageSTR, type(ageSTR))
print(" ")

#-------Strings-----

city="jerusalem"

print(city[0])
print(city[-1]) #(last character)
print(city[0:4]) #to print a range
print(len(city))

statement= "I live in " + city #concatination
print(statement)

#some string methods
print(city.upper())
print(city.lower())
print(city.replace("m", "n"))
print(f"i live in {city} and I am {age} years old")
print(" ")

#------ Conditionals -----

x=int(input("enter a number: "))
if x<10:
    print("small number")
elif x>10:
    print("large number")
else:
    print("number 10")

#ternary if statement

time=10
status= "working" if time >=8 else "not working"
print(status)
print(" ")

#----- Loops ----

#for loop
for i in range(5):    # for loop for numbers
    print(i)
print(" ")

for letter in "Rahaf":   #foor loop for strings
    print(letter)
print(" ")

#while loop
count=0
while count<5:
    print("count is: ", count)
    count+=1
print(" ")

#stop the loop early
for i in range(10):
    if i==3:
        break
    print(i)
print(" ")

#skip for this iteration
for i in range(5):
    if i==3:
        continue
    print(i)
print(" ")

#----- Function ------

#first function
def greeting(name):
    print("Hello " + name)
greeting("Rahaf")
print(" ")

#second function
def add(a,b):
    return a+b
result= add(3,4)
print(result)
print(" ")

#function using default
def greetWithDefault(name="guest"):
    print("welcome,", name)

greetWithDefault()
greetWithDefault("Fara")
print(" ")

#function with no number of args
def total(*numbers):
    return sum(numbers)
print(total(1,2,3,4,5,6))
print(" ")

#----- Data Structure ------

#list: ordered, changeable and allows duplicates
fruits= ["apple", "banana", "cherry"]
fruits.append("orange")
fruits[0]= "grape"
print(fruits)
print(fruits[1])
print(" ")

#tuple: ordered, unchangeable(immutable)
coordinates=(10,20)
print(coordinates[0])
print(" ")

#set: unordered, no duplicates
numbers={1,2,3,3,2}
print(numbers)
numbers.add(4)
print(numbers)
print(" ")

#dictionary: key-value pairs
student={"name": "Lamis", "age": 33}
print(student["name"])
student["age"]= 32
student["major"]= "Law"
print(student)
print(" ")

for key,value in student.items():
    print(key, ":", value)
print(" ")

#-----OOP-----

class Animal:
    def __init__(self, name, sound, food ):
        self.name=name
        self.sound=sound
        self.food=food

    def speak(self):
        print(f"{self.name} says {self.sound}")

    def eat(self):
        print(f"{self.name} eats {self.food}")


#objects from the class
animal1 = Animal("Alex", "mooo", "grass")
animal2 = Animal("rex", "rooor", "meat")

animal1.eat()
animal1.speak()
animal2.speak()
print(" ")

#inheritance
class Dog(Animal):
    def __init__(self, name, breed, food):
        super().__init__(name,sound="woof", food=food)
        self.breed=breed   #new attribute special for this class

    def fetch(self):
        print(f"{self.name} fetched the ball!")

    def speak(self):
        super().speak()
        print(f"{self.name} is a {self.breed}")

#testing
dog1= Dog("milo", "golden retriever", "dog food")
dog1.eat()
dog1.speak()
dog1.fetch()