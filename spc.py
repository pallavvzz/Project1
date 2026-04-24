print("================WELCOME TO THE GAME====================")
print(" ")
print("Rules of the game:")
print("                  ")
print("->Rock crushes Scissors")
print("->Paper covers Rock")
print("->Scissors cuts Paper")
print(" ")
print("=======================================================")
print(" ")
import random
while True:
    user=input("Enter your choice (Stone/Paper/Scissor): ")
    choice=["Stone","Paper","Scissor"]
    comp=random.choice(choice)
    print("your choice: ", user)
    print("my choice: ", comp)
    if user not in choice:
        print("invalid input")
    elif user==comp:
        print("oh, its a draw")
    elif (comp=="Stone" and user=="Paper") or \
        (comp=="Paper" and user=="Scissor") or \
        (comp=="Scissor" and user=="Stone"):
        print("YOU WON!!")
    else:
        print("I WON!!")
    choice2=input("do you want to Play again?,(Y/N): ")
    if choice2=="N":
        print("Thanks for playing :)")
        break








