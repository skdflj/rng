from random import randint

number = randint(1, 2)
input = int(input("enter your guess: "))

if input == number:
    print("wow you guessed it!!")
else:
    print("noob you failed")