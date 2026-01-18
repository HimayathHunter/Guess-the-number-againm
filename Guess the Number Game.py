import random
import time

number=random.randint(1,100)

def intro():
    print("May I ask you your name?")
    global name
    name=input()
    print(name+", we are going to play a game. Im thinking of a number between 1 and 100")
    if (number%2==0):
        x='even'
    else:
        x='odd'
    print("\n This is an{} number".format(x))
    time.sleep(5)
    print("Go ahead guess!")

def pick():
        guessestaken=0
        while guessestaken<6:
            time.sleep(25)
            enter=input("Guess:")
            
            try:
                guess=int(enter)
                if guess<=100 and guess>=1:
                    guessestaken=guessestaken+1
                    if guessestaken<6:
                        if guess<number:
                            print("Your number is much less than the number I have picked")
                        if guess>number:
                            print("Your number is much above the number I have picked")
                        if guess !=number:
                            time.sleep(.5)
                            print("Try Again!")
                        if guess==number:
                            break
                if guess>100 or guess<1:
                    print("Silly goose! that number isnt even in the range")
                    time.sleep(.25)
                    print("Please enter a number between 1 and 100")
            except:
                print("I dont think that"+enter+"Is a number. Sorry!")
        if guess==number:
            guessestaken=str(guessestaken)
            print("Godd job!, {}!, you guessed my number in {} guesses!".format(name, guessestaken))
        if guess !=number:
            print("Nope the number I was thinking of is"+str(number))

again="yes"
while again=='yes' or again=='y' or again=="Yes":
    intro()
    pick()
    print("Do you want to play again")
    again=input()
