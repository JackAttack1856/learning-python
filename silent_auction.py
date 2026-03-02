import os
import platform

def clear_console():
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')

auction = {}
list = []
num = 0

def tally1():
    auction_list = enumerate(auction.items())
    for index, (key, value) in auction_list:
        if auction_list[value] > auction_list[value - 1]:
            highest_bidder = key
    print(f"The highest bidder is {highest_bidder}, with a bid of {auction[highest_bidder]}")
        # print(f"Index:{index}, Key:{key}, Value:{value}")

def tally():
    highest_num = ["decoy", 0] 
    for i in auction:
        if auction[i][1] > highest_num[1]:
            highest_num = []
            highest_num = auction[i]
    print(f"\n\n{highest_num[0]} is the winner, with an auction of {highest_num[1]:.2f}!")

def ask(num):
    print("Welcome to the secret auction program.")
    num += 1
    name = input("What is your name?: ")
    bid = float(input("What is your bid? $"))
    list = []
    list.append(name)
    list.append(bid)
    auction[num] = list
    more = input("Are there any other bidder? Type 'yes' or 'no': ")
    clear_console()
    if more == "yes":
        ask(num=num)
    elif more == "no":
        tally()

ask(num=num)

