def display_status(players):
    print("\n--- Current Game State ---")
    for name, stats in players.items():
        print(f"{name}: {stats['life']} Life | Tax: +{stats['tax']}")
    print("--------------------------")


def main():
    print("MTG Commander Life & Tax Tracker (4-Player Pod)")
    players = {
        "Player 1": {"life": 40, "tax": 0},
        "Player 2": {"life": 40, "tax": 0},
        "Player 3": {"life": 40, "tax": 0},
        "Player 4": {"life": 40, "tax": 0}
    }

    while True:
        display_status(players)
        choice = input("\n[1] Update Life  [2] Cast Commander  [Q] Quit: ").strip().lower()
        
        if choice == "q":
            print("Game ended.")
            break
        elif choice == "1":
            # TODO: Ask which player (1-4) and how much life to add/subtract
            print("Life update coming soon...")
        elif choice == "2":
            # TODO: Ask which player (1-4) cast their commander and add +2 to tax
            print("Commander tax update coming soon...")
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
