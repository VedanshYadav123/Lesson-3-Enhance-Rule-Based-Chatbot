import random 

places = {
    "beach": ["Bali", "Maldives"],
    "mountain": ["Himalayas", "Alps"],
    "city": ["Tokyo", "Paris"]
}

jokes = [
    "Why dodn't programmers like nature? Too many bugs!"
    "Why did the computer go to the doctor? It had a virus!"
]
print("Welcome to the travel assistant!")
while True:
    c = input("\nrecommed / packing / joke / exit: ").lower()

    if c == "recommed":
        t = input("beach, mountain, or city? ").lower()
        if t in places:
            print("Visit", random.choice(places[t]))
        else:
            print("Not available.")

    elif c == "packing":
        d = input("Days!")
        print(f"Pack clothes, charger, and toiletries for{d} days.")

    elif c == "joke":
        print(random.choice(jokes))

    elif c == "exit":
        print("Goodbye!")
        break

    else:
        print("Invailid choice.")