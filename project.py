import random

com = random.randint(1,100)

count = 0

while count > 0:
    count
    user = int(input("enter your number = "))
    
    if com == user:
        print("you won men ...")
        break
    
    elif user > com:
         print("too high , guess lower value")
    
    elif user < com:
         print("too lower , guess higher value")



    count -=1






import random

count = 3
while count > 0:
    com = random.choice(["stone","paper","scissors"])

    print(f"you have only {count} attempt")

    user = input("(stone , paper , scissors) choice anyone = ")
    
    if com == "paper" and user == "scissors" or com == "stone" and user == "paper" or com == "scissors" and user == "stone":
        print("user is win...")
        break

    elif com == user:
        print(" match is tie...")
   
    else:
        print("computer is win...")
    count -=1
print("your attempt is over")


