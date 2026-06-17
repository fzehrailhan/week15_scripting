import random

people = []

for i in range(6):
    people.append(input("Name: "))

bullet = random.randint(1, 6)

for i in range(6):
    if i + 1 == bullet:
        print(people[i], "died")
        people.pop(i)
        break
    else:
        print(people[i], "survived")

print("Alive:", people)