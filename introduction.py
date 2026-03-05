lstTeams = ["University of Utah", "Utah State", "UVU", "BYU", "TCU", "Oregon", "Stanford"]

def game_intro() :
    # Print the introduction and the rules
    print("Welcome to the Women's Soccer Season Simulator!\n")
    print("Rules:")
    print("     - Choose your home team from the list.")
    print("     - Select opponets and simulate games.")
    print("     - Scores are ranodmly generated (no ties, 0-3).")
    print("")

    # User inputs their name
    # If the user does not input a string for their name, ask again until they do
    while True :
        sName = input("Enter your name: ")
        if sName.isnumeric() :
            print("\nInvalid entry. Please enter a name, not a number.\n")
        else :
            break

    # Using their name, print a welcome message
    print(f"\nWelcome, {sName}! Let's play some soccer!\n")

    # return the user's name
    return sName

game_intro()
