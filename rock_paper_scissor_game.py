import random

computer_choice = random.choice ([0 , 1 , 2]) #rock = 0 , paper = 1 , scissor = 2

your_choice = input("Enter your choice : ")

yourDict = {"r" : 0 , "p" : 1 , "s" : 2}

reverseDict = {0 : "Rock" , 1 : "Paper" , 2 : "Scissor"}

you = yourDict[your_choice]

print (f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer_choice]}")

if (computer_choice == you) :

    print ("Draw , Play again")

else :

    if (computer_choice == 0 and you == 1) :

        print ("You win\nYour Paper covers the Rock")

    elif (computer_choice == 0 and you == 2) :

        print ("You lose\nRock breaks your scissor")

    elif (computer_choice == 1 and you == 0) :

        print ("You lose\nPaper covers your Rock")

    elif (computer_choice == 1 and you == 2) :

        print ("You win\nYour Scissor cuts the Paper")

    elif (computer_choice == 2 and you == 0) :

        print ("You win\nYour Rock breaks the Scissor")

    elif (computer_choice == 2 and you == 1) :

        print ("You lose\nScissor cuts your Paper")

    else :

        print ("something is wrong!")