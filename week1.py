import random

def diceVakifEczaci():
    vakif = 0
    eczaci = 0
    draw = 0

    for i in range(10000):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)

        if dice1 % 2 == 0 and dice2 % 2 == 0:
            eczaci += 1

        elif dice1 % 2 == 1 and dice2 % 2 == 1:
            vakif += 1

        else:
            draw += 1

    print("VakıfBank wins =", vakif)
    print("Eczacıbaşı wins =", eczaci)
    print("Draws =", draw)

    print("VakıfBank % =", vakif / 10000 * 100)
    print("Eczacıbaşı % =", eczaci / 10000 * 100)
    print("Draw % =", draw / 10000 * 100)

diceVakifEczaci()