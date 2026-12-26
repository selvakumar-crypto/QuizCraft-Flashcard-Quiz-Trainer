from models import QuizSession
from storage import load_decks, load_progress, save_result
def show_stats(progress, player):
    player_data = progress.get(player)

    if not player_data:
        print("\nNo quiz history yet. Play a quiz first.")
        return
    
    print(f"\n===== Statistics for {player} =====")
    for deck_name, data in player_data.items():
        print(f"\nDeck: {deck_name}")
        print(f"Attempts: {data['attempts']}")
        print(f"Best score: {data['best_score']}")
        if data["history"]:
            last = data["history"][-1]
            print(f"Last score: {last['score']}/{last['total']}")
            print(f"Last played: {last['date']}")

def choose_deck(decks):
    print("\nChoose a deck:")
    for index, deck in enumerate(decks, start=1):
        print(f"{index}. {deck.name}")

    try:
        choice = int(input("Enter deck number: "))
        if 1 <= choice <= len(decks):
            return decks[choice - 1]
    except ValueError:
        pass

    print("Invalid deck selection.")
    return None

def play_quiz(decks, progress, player):
    deck = choose_deck(decks)
    if deck is None:
        return

    print(f"\nStarting {deck.name} quiz!")
    session = QuizSession(deck)
    result = session.run(input)

    print("\n===== Quiz Result =====")
    print(f"Player: {player}")
    print(f"Deck: {result['deck']}")
    print(f"Score: {result['score']}/{result['total']}")

    save_result(progress, player, result)
    print("Your progress has been saved.")

def practise_mistakes(decks, progress, player):
    player_data = progress.get(player, {})
    available = [
        deck for deck in decks
        if player_data.get(deck.name, {}).get("mistakes")
    ]

    if not available:
        print("\nNo saved mistakes to practise. Complete a quiz first.")
        return

    print("\nDecks with saved mistakes:")
    for index, deck in enumerate(available, start=1):
        print(f"{index}. {deck.name}")

    try:
        choice = int(input("Choose a deck: "))
        if not 1 <= choice <= len(available):
            raise ValueError
    except ValueError:
        print("Invalid selection.")
        return

    selected = available[choice - 1]
    mistake_data = player_data[selected.name]["mistakes"]

    from models import Deck
    mistake_deck = Deck(selected.name + " - Practice", mistake_data)
    result = QuizSession(mistake_deck).run(input)
    print(f"\nPractice score: {result['score']}/{result['total']}")

def main():
    decks = load_decks()
    progress = load_progress()

    player = input("Enter your player name: ").strip()
    if not player:
        player = "Guest"

    while True:
        print("\n========== QUIZCRAFT ==========")
        print("1. Play quiz")
        print("2. View my statistics")
        print("3. Practise mistakes")
        print("4. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            play_quiz(decks, progress, player)
        elif choice == "2":
            show_stats(progress, player)
        elif choice == "3":
            practise_mistakes(decks, progress, player)
        elif choice == "4":
            print("Thank you for using QuizCraft. Goodbye!")
            break
        else:
            print("Please enter 1, 2, 3 or 4.")

if __name__ == "__main__":
    main()
