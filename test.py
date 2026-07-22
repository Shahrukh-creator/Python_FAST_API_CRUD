
import os





# PYTHON FUNDAMENTALS

# Item = "Banana"
# item = "Apple"
# item_name = "Orange"

# print("Hello " + item_name)

# integer = 123
# name = 'Mario'
# string_number = '22'

# print(name + string_number)


# a = 5
# b= 10

# addition = a + b
# subtraction = a - b
# multiply = a * b
# divide = a / b
# power = a ** b

# print("Addition: ", addition)
# print("Subtraction: ", subtraction)
# print("Multiplication: ", multiply)
# print("Division: ", divide)
# print("Power: ", power)



# age = 10
# isHappy = 'true'

# if isHappy == 'true':
#     print("I am happy")
# else:
#     print("I am not happy")



# for i in range(3):
#     print("Hello World", i + 1)


# print(range(3))



# mame_list = ["Mario", "Luigi", "Peach", "Yoshi"]

# for name in mame_list:
#     print(name)



# i = 0

# while i < 5:
#     i = i + 1
#     print(i)



# while True:
#     user_input = input("Enter Something:  ")

#     if user_input == '0':
#      print("We are Done here")
#      break




# def say_hello(name):
#     print('hey there', name)

# say_hello('john')
# say_hello('ayla')
    

# def get_internet():
#     pass

# def run_game():
#     pass


# number = input("Plese provide a number:  ")

# try:
#     print(int(number) + 10)
# except:
#     print("That is not a valid number")

# PYTHON FUNDAMENTALS











# OOP

# class Microwave:
    
#     # self is the instance of the class microwave
#         def __init__(self, brand, model):
#             self.brand = brand
#             self.model = model
#             self.turned_on = False
        
#         def turn_on(self):
#           if self.turned_on:
#             print(f'{self.brand} Microwave is already on')
#           else:
#             self.turned_on = True
#             print(f'{self.brand} Microwave is now on')

#         def turn_off(self):
#           if self.turned_on:
#             self.turned_on = False
#             print(f'{self.brand} Microwave is now off')
#           else:
#             print(f'{self.brand} Microwave is already off')

#         def run(self, time):
#           if self.turned_on:
#             print(f'{self.brand} Microwave is running for {time} seconds')
#           else:
#             print(f'{self.brand} Microwave is off. Please turn it on first')

#         # Dunder Methods
#         def __str__(self) -> str:
#             return f'Microwave: {self.brand} {self.model}'
#         def __repr__(self):
#             return f'Microwave({self.brand}, {self.model})'

# smeg: Microwave = Microwave("Smeg", "SMG-123")

# # print(smeg.brand)
# # print(smeg.model)

# # smeg.turn_on()
# # smeg.run(30)
# # smeg.turn_off()
# # smeg.run(10)

# bosch: Microwave = Microwave("Bosch", "BOS-456")

# # print(bosch.brand)
# # print(bosch.model)

# # bosch.turn_on()
# # bosch.run(30)
# # bosch.turn_off()
# # bosch.run(10)

# print(smeg)
# print(repr(bosch))


# OOP












# FILE HANDLING

# r = Read
# a = Append
# w = write
# x = create

# f = open("names.txt")

# print(f.read())
# print(f.read(4))

# print(f.readline())
# print(f.readline())


# for line in f:
#     print(line.strip())

# f.close()

# try:
#     f = open("names.txt")
#     print(f.read())
# except:
#     print("File not found")
# finally:
#     f.close()


# Append -- create a new file if it doesn't exist
# f = open("names.txt", "a")
# f.write("Mario\n")
# f.close()

# f = open("names.txt")
# print(f.read())
# f.close()

# # w = Write --- overwrite
# f = open("context.txt", "w")
# f.write("This is a new file data\n")
# f.close()

# f = open("context.txt")
# print(f.read())
# f.close()



# Two ways to create a new file

# Opens a file for writing. If the file already exists, it will be overwritten. If the file does not exist, a new file will be created.

# f = open("new_file.txt", "w")
# f.close()

# if not os.path.exists("another_file.txt"):
#     f = open("another_file.txt", "x")
#     f.close()

# Delet file

# if os.path.exists("another_file.txt"):
#     os.remove("another_file.txt")
# else:
#     print("File does not exist")



# with open("names.txt") as f:
#     print(f.read())


# with open("names.txt", "a") as f:
#     f.write("Luigi\n")



# FILE HANDLING

