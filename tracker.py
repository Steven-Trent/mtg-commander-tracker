# Program: MTG Commander Life & Tax Tracker
# Description: Tracks 40 starting life and +2 commander tax for a 4-player MTG pod.
# Author: Steven Trent
# Date: December 2026

def get_players():
    """Prompts for 4 custom player names, defaulting to Player 1-4 if blank."""
    players = {}
    for i in range(1, 5):
        name = input(f"Enter name for Player {i} (or press Enter): ").strip() or f"Player {i}"
        if name in players:
            name = f"{name} ({i})"
        players[name] = {"life": 40, "tax": 0}
    return players

def display_status(players):
    """Displays each player's current life total and commander tax."""
    print("\n--- Current Game State ---")
    for idx, (name, stats) in enumerate(players.items(), start=1):
        print(f"[{idx}] {name}: {stats['life']} Life | Tax: +{stats['tax']}")
    print("--------------------------")

def select_player(players):
    """Prompts user to pick a valid player number (1-4) and returns their name."""
    names = list(players.keys())
    try:
        num = int(input("Select player number (1-4): "))
        if 1 <= num <= len(names):
            return names[num - 1]
    except ValueError:
        pass
    print("Invalid player selection.")
    return None

def main():
    """Runs the main game loop for updating life totals and commander tax."""
    print("MTG Commander Life & Tax Tracker (4-Player Pod)")
    players = get_players()

    while True:
        display_status(players)
        choice = input("\n[1] Update Life  [2] Cast Commander  [Q] Quit: ").strip().lower()

        if choice == "q":
            print("Game ended.")
            break
        elif choice in ("1", "2"):
            player = select_player(players)
            if not player:
                continue
            if choice == "1":
                try:
                    change = int(input(f"Enter life change for {player} (e.g., -5 or 4): "))
                    players[player]["life"] += change
                except ValueError:
                    print("Invalid number. Life not updated.")
            else:
                players[player]["tax"] += 2
                print(f"{player} cast their commander! Tax is now +{players[player]['tax']}.")
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
