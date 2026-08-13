import random 

computer = random.randint(1,100)
attempts = 0
max_no = 5

print("🎮 Welcome to Guess the Number Game!")
print("⚠️ You have only 5 chances!")

while (attempts < max_no):

    user = input("gauss the number between(1 to 100) and to quit(q):  ")
    attempts+=1

    if(user == "q"):
        print("👋 You exited the game!")
        break

    user = int(user)
    
    if(user == computer):
        print(f"🎉🎯 Correct! You guessed it in {attempts} attempts 😎")
        break

    elif(user > computer):
        print("📉 Too high! Try smaller number")

    else:
         print("📈 Too low! Try bigger number")        

if(user != computer):
    print("____GAME OVER___")