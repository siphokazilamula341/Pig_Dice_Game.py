players=input("How many people are playing? ")
if players.isdigit():
    players=int(players)
    if players>0:
        print("Valid number of players, game can begin. Good luck!")
        print("The number of players is", players)
    else:print("Error, number of players must be greater than 0")
else: print("invalid, enter number > 0")

import random
def roll():
    minimum=1
    maximum=6
    roll=random.randint(minimum,maximum)
    return roll

player_scores={}
while players>=0:
    name=input()
    if name.isalpha():
        if name.lower()=="done":
            break
    if name.isdigit():
        print ("Error, you have entered a number")
        continue
    score=roll()
    player_scores[name]=score
    print(player_scores.items())
    players=players-1
    if players==0: 
        break