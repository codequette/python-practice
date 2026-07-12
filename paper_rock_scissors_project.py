player_wins = 0
computer_wins = 0

import random

while player_wins < 2 and computer_wins < 2:
  print("Hi! Let's play rock, paper, or scissors!")
  player_choice = input("Please choose rock, paper, or scissors: ").lower()
  choices = ["rock","paper","scissors"]
  computer_choice = random.choice(choices)
  print(f"Computer chose: {computer_choice}")

  if (player_choice == "rock" and computer_choice == "scissors") or (player_choice == "scissors" and computer_choice == "paper") or (player_choice == "paper" and computer_choice == "rock"):
    winner = "Player"
    print("You won!")
    player_wins += 1
  elif player_choice == computer_choice:
    winner = "Tie"
    print("It's a tie!")
  else:
    winner = "Computer"
    print("Computer won!")
    computer_wins += 1
  
  print(f"Current Score - Player: {player_wins}, Computer: {computer_wins}")

if player_wins > computer_wins:
  print(f"Final Score - Player: {player_wins}, Computer: {computer_wins}")
  print("Congratulations! You won the game!")
else:
  print(f"Final Score - Player: {player_wins}, Computer: {computer_wins}")
  print("Sorry, try again! Computer won!")