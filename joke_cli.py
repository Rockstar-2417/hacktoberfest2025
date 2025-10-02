import random

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why do Java developers wear glasses? Because they don't C#.",
    "I would tell you a UDP joke, but you might not get it."
]

def main():
    print("Random Joke Generator 😆")
    while True:
        input("Press Enter to get a joke (or type 'exit'): ")
        print(random.choice(jokes))
        break

if __name__ == "__main__":
    main()
