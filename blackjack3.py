import random
from simple_term_menu import TerminalMenu

deck = []
data = {"player": [0, [], []], "dealer": [0, [], []]}
game_over = False

def assemble_deck():
    cards = ["A","2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    for item in cards:
        deck.extend([item] * 4)

def deal(card_num, player):
    for i in range(0, card_num):
        index = random.randrange(len(deck))
        card = deck.pop(index)
        data[player][1].append(card)
    # print(data[player][1])

def calc_value(player):
    data[player][2] = []
    for i in data[player][1]:
        if i == "A":
            data[player][2].append(11)
        elif i in ["J", "Q", "K"]:
            data[player][2].append(10)
        else: 
            data[player][2].append(int(i))
    ace_swap(player=player)
    # print(f"{player}'s hand: {data[player][1]}, value: {data[player][2]}")

def ace_swap(player):
    while sum(data[player][2]) > 21 and 11 in data[player][2]:  # repeats multiple times if the condition is true
        index = data[player][2].index(11)
        data[player][2][index] = 1
    calc_score(player=player)

def calc_score(player):
    score = sum(data[player][2])
    data[player][0] = score


def what_to_show():
    dealer_hand_to_show = data["dealer"][1][:len(data["dealer"][1]) -1]
    print(f"\nYour cards: {data["player"][1]}, Your score: {data["player"][0]}\nDealer's cards: {dealer_hand_to_show} + one more face down")

def hit_or_stand():
    print("\nWould you like to Hit or Stand?")
    options = ["Hit", "Stand"]
    menu = TerminalMenu(options)
    index = menu.show()
    selection = options[index]
    if selection == "Hit":
        hit()
        # what_to_show()
    elif selection == "Stand":
        stand()

def init():
    assemble_deck()
    for i in data:
        deal(card_num=2, player=i)
        calc_value(player=i)
        # print(f"{i}'s hand: {data[i][1]}, value: {data[i][2]}, score: {data[i][0]}")
    what_to_show()
    hit_or_stand()

def compare():
    if data["dealer"][0] < data["player"][0] < 22: 
        print("\nYou win!")
        over()
    elif data["player"][0] < data["dealer"][0] < 22:
        print("\nYou Lost!")
        over()
    elif data["player"][0] == data["dealer"][0]:
        print("\nDraw!")
        over()
    else: 
        bust_check()
        over()

def over():
    global game_over
    for i in data:
        print(f"\n{i.capitalize()}: {data[i][1]}, value: {data[i][2]}, score: {data[i][0]}")
    game_over = True
    go_again()
    
def check_16():
    if data["dealer"][0] < 17:
        deal(card_num=1, player="dealer")
        calc_value(player="dealer")
        bust_check()
        check_16()

def hit():
    deal(card_num=1, player="player")
    calc_value(player="player")
    bust_check()
    if game_over == False:
        hit_or_stand()

def bust_check():
        if data["player"][0] > 21:
            print(f"\nYou busted! Dealer won!")
            over()
        elif data["dealer"][0] > 21:
            print(f"\nDealer busted! You won!")
            over()
        else:
            what_to_show()

def stand():
    check_16()
    if game_over == False:
        compare()

def go_again():
        global game_over
        global deck
        global data
        if game_over == True:
            print("\nWould you like to play again?")
            options = ["Yes", "No"]
            menu = TerminalMenu(options)
            index = menu.show()
            selection = options[index]
            if selection == "Yes":
                game_over = False
                deck = []
                data = {"player": [0, [], []], "dealer": [0, [], []]}
                init()
            elif selection == "No":
                print("Goodbye!")

while True:
    if game_over == False:
        init()
        break
