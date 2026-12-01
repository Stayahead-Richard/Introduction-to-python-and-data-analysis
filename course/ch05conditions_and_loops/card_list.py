# print out the contents of a pack of playing cards using lists

suits = ["Spades", "Hearts", "Clubs", "Diamonds"]
faces = ["Jack", "Queen", "King", "Ace"]

for suit in suits:

    for card_count in range(2, 11):
        print(card_count, "of", suit)

    for face in faces:
        print(face, "of", suit)