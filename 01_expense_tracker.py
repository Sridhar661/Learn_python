import  random

while True:
    choice = input("Roll the dice(y/n) y for yes and n for no : ").lower()
    if choice == 'y':
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        print(f"({die1} , {die2})")
    elif choice == 'n':
        print("thanks for playing")
    else:
        print("invalid choice")    


        

        
