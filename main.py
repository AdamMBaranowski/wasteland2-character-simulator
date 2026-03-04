from character_classes import CHARACTER_CLASSES
from simulator import backtrack, ATTRIBUTES

def run_simulator():
    while True:
        print("\nAvailable character classes:")
        for i, cls in enumerate(CHARACTER_CLASSES):
            print(f"{i+1}. {cls['name']}")
        print("0. Exit")

        try:
            choice = int(input("Select a character class by number: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 0:
            print("Exiting.")
            break

        if not 1 <= choice <= len(CHARACTER_CLASSES):
            print("Invalid selection!")
            continue

        char_class = CHARACTER_CLASSES[choice - 1]
        valid_builds = []
        backtrack(0, [], 0, char_class["requirements"], valid_builds)

        print(f"\nClass '{char_class['name']}' has {len(valid_builds)} valid builds.")

        if valid_builds:
            show = input("Print all builds? (y/n): ").lower()
            if show == 'y':
                for b in valid_builds:
                    print(dict(zip(ATTRIBUTES, b)))
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    run_simulator()