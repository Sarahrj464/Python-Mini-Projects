import random

def game():
  n=random.randint(1,100)
  a=-1
  guesses=1
  while a!=n and guesses<=10:
    a=int(input("Guess number (1-100): "))
    if a>n:
      print("Lower number please")
      guesses+=1
    elif a<n:
      print("Higher number please")
      guesses+=1

  if (a!=n):
    print(f"Game over! The correct number was {n}")
  else:
    print(f"You guessed the number {n} in {guesses} attempts")
    
game()
while True:
  again = input("Play again? y/n: ")
  if again=='y':
    game()
  else:
    print("Thanks for playing...")
    break