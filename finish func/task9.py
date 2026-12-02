import random

def tournament(me, comp):
    moves = {
        1: "rock",
        2: "paper",
        3: "scissor"
    }
    
    for i in range(3):
        comp.append(random.randint(1, 3))
        
    for i in range(3):
        comp_word = moves[comp[i]]
        
        if me[i] == comp_word:
            outcome = "Draw"
        elif (me[i] == "rock" and comp_word == "scissor") or \
             (me[i] == "paper" and comp_word == "rock") or \
             (me[i] == "scissor" and comp_word == "paper"):
            outcome = "Win"
        else:
            outcome = "Lose"
            
        print(f"Round {i + 1}: {me[i]} vs {comp_word} -> {outcome}")

my_moves = input("Enter 3 moves separated by spaces: ").lower().split()
computer = []

tournament(my_moves, computer)