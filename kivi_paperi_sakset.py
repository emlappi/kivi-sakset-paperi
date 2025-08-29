
import random
playing = True
#loop
while playing == True:
    #kysytään pelataanko konetta vai ihmistä vastaan
    print("DO YOU WANNA PLAY WITH THE MIGHTY COMPUTER or with a mortal soul?")
    print("")
    print("Type: computer if you want to play with a computer")
    print("Or type: friend, if you want to play with a friend")
    player = input("Who do you choose? ")
    print("")

    while player != "computer" and player != "friend":
        print("WHO IS THIS?")
        print("TRY AGAIN")
        print("")
        player = input("Who do you choose? ")

        # Pelaaja pelaa ihmistä vastaan
    if player == "friend":
        print("okey choise")
        print("")
        player1 = input("Player 1 give me your name: ")

        # kysytään asetta ja kysy niin pitkään että annat oikean aseen
        print(f"Choose your weapon {player1}")
        print("rock, paper or scissors")
        print("")
        weapon1 = input("Your weapon: ")
        while weapon1 != "rock" and weapon1 != "paper" and weapon1 != "scissors":
            print("Try giving weapon again")
            print("")
            weapon1 = input("Your weapon: ")
            print("")

        # luodaan 2 pelaaja ja sille ase
        player2 = input("Player 2 give me your name: ")
        print(f"Choose your weapon {player2}")
        print("rock, paper or scissors")
        print("")
        weapon2 = input("Your weapon: ")
        while weapon2 != "rock" and weapon2 != "paper" and weapon2 != "scissors":
            print("Try giving weapon again")
            print("")
            weapon2 = input("Your weapon: ")
            print("")


        # luodaan peli

        # SINÄ OLET KIVI
        if weapon1 == "rock" and weapon2 == "paper":
            print(f"you have been blessed with VICTORY {player2}")
        elif weapon1 == "rock" and weapon2 == "scissors":
            print(f"you have been blessed with VICTORY {player1}")

        # SINÄ OLET PAPERI
        elif weapon1 == "paper" and weapon2 == "scissors":
            print(f"you have been blessed with VICTORY {player2}")
        elif weapon1 == "paper" and weapon2 == "rock":
            print(f"you have been blessed with VICTORY {player1}")

        # SINÄ OLET SAKSET
        elif weapon1 == "scissors" and weapon2 == "rock":
            print(f"you have been blessed with VICTORY {player2}")
        elif weapon1 == "scissors" and weapon2 == "paper":
            print(f"you have been blessed with VICTORY {player1}")
        else:
            print("It´s the Tie fighters!!")


#Jos pelaaja pelaa tietokonetta vastaan
    if player == "computer":
        print("goood good")
        print("")
        player1 = input("give me your mortal name: ")
        print("")
        print(f"Choose your weapon {player1}")
        print("rock, paper or scissors")
        weapon = input("Your weapon: ")
        while weapon != "rock" and weapon != "paper" and weapon != "scissors":
            print("Try giving weapon again")
            weapon = input("Your weapon: ")

        # luodaan koneelle ase
        weapons = ["rock", "paper", "scissors"]
        ai_weapon_num = random.randint(0, 2)
        ai_weapon = weapons[ai_weapon_num]
        print("")
        print(f"THE POWERFUL COMPUTER HAS CHOSEN: {ai_weapon}")

        # luodaan peli
        if weapon == ai_weapon:
            print("It´s the Tie fighters!!")

        # SINÄ OLET KIVI
        elif weapon == "rock" and ai_weapon == "paper":
            print(f"YOU LOOOOSE {player1}")
        elif weapon == "rock" and ai_weapon == "scissors":
            print(f"you have been blessed with VICTORY {player1}")

        # SINÄ OLET PAPERI
        elif weapon == "paper" and ai_weapon == "scissors":
            print(f"YOU LOOOOSE {player1}")
        elif weapon == "paper" and ai_weapon == "rock":
            print(f"you have been blessed with VICTORY {player1}")

        # SINÄ OLET SAKSET
        elif weapon == "scissors" and ai_weapon == "rock":
            print(f"YOU LOOOOSE {player1}")
        elif weapon == "scissors" and ai_weapon == "paper":
            print(f"you have been blessed with VICTORY {player1}")
    print("")
    again = input("Do you wanna play again? Y/N ")

#looppi jolla pelaaja valitsee joko lopettavansa taikka pelaavansa uudelleen
    while again != "Y" and again != "N":
        print("NAni?")
        again = input("Do you wanna play again? Y/N ")
    if again == "Y":
        playing = True

    elif again == "N":
        playing = False
        print("Thank you for playing :)")

    print("")
    print("")

