'''
Print out the contents of a pack of playing cards
For each suit print out the number cards (2 to 10)
then the face cards (Jack, Queen, King, Ace)
Then do the same for the next suit 
'''
suit_count = 1

while suit_count <= 4:

    if suit_count == 1:
        suit = "Spades"
    elif suit_count == 2:
        suit = "Hearts"
    elif suit_count == 3:
        suit = "Clubs"
    else:
        suit = "Diamonds"

    card_count = 2
    while card_count <= 14:

        if card_count <= 10:
            print(card_count, "of", suit)
        else:
            if card_count == 11:
                face = "Jack"
            elif card_count == 12:
                face = "Queen"
            elif card_count == 13:
                face = "King"
            else:
                face = "Ace"

            print(face, "of", suit)

        card_count += 1
    suit_count += 1