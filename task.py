import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

signs = [rock,paper,scissors]
        #0,    1 ,   2
player = int(input("What do you choose? Type 0 for Rock. 1 for Paper or 2 for Scissors. \n"))
player_action = signs[player]
print(player_action)
computer_action = random.choice(signs)
print("Computer chose: ")
print(computer_action)
if player_action == computer_action:
    print("Its' a draw")
elif player_action == signs[2] and computer_action == signs[1]:
    print("You Win!")
elif player_action == signs[1] and computer_action == signs[0]:
    print("You Win!")
elif player_action == signs[0] and computer_action == signs[2]:
    print("You Win!")
else:
    print("You lose.")



