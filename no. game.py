import random
a = True
no = str(random.randint(11,15))
print ("I will generate a no. between 11 and 15, try to guess it")
print ("the game will end when u guess it write")
while a:
    guess = input("Enter a no. that u think i am thinking of:")
    if no == guess:
        print ("you win!")
        print ("the no. was",no)
        break
    else:
        print("you didnt guess it, Try again")