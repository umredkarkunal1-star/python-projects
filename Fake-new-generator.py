# fake news generator

import random

subjects = [
    "Government agents",
    "Aliens",
    "A suspicious cat",
    "Scientists",
    "An angry grandmother",
    "NASA interns",
    "Time travelers",
    "A mysterious baba",
    "Hackers",
    "A billionaire penguin",
    "Secret police",
    "A ghost",
    "An AI robot",
    "A cursed influencer",
    "A monkey army",
    "Undercover pigeons",
    "A forgotten king",
    "Zombie students",
    "A haunted teacher",
    "An invisible man",
    "A talking dog",
    "The moon people",
    "Ancient robots",
    "A fake superhero",
    "A secret cult",
    "The internet mafia",
    "A vampire scientist",
    "Mutant cows",
    "A psychic child",
    "Dark web hackers"
]

actions = [
    "accidentally opened",
    "secretly built",
    "stole",
    "summoned",
    "destroyed",
    "leaked",
    "ate",
    "kidnapped",
    "launched",
    "activated",
    "hacked",
    "discovered",
    "banned",
    "froze",
    "exploded",
    "revealed",
    "hid",
    "captured",
    "teleported",
    "unleashed",
    "cloned",
    "investigated",
    "turned into",
    "escaped from",
    "started worshipping",
    "sold on dark web",
    "accidentally married",
    "buried",
    "trapped inside",
    "made illegal"
]

places_and_things = [
    "a haunted toilet",
    "the moon prison",
    "a secret underground city",
    "an ancient cursed laptop",
    "Area 51's basement",
    "a giant invisible chicken",
    "a mysterious black hole",
    "the world's largest samosa",
    "a flying auto rickshaw",
    "a time machine",
    "a cursed WhatsApp group",
    "a secret alien temple",
    "the lost city of Atlantis",
    "an evil AI refrigerator",
    "a haunted gaming PC",
    "a portal to another dimension",
    "a talking potato",
    "an underwater village",
    "the president's secret bunker",
    "a ghost-controlled drone",
    "an abandoned laboratory",
    "a magic nuclear submarine",
    "a zombie factory",
    "the forbidden cave",
    "an invisible school",
    "a cursed meme folder",
    "a dragon egg",
    "the world's smartest buffalo",
    "a secret island full of robots",
    "a radioactive banana"
]

times = [
    "yesterday",
    "this morning",
    "last week",
    "five minutes ago",
    "during the full moon",
    "at midnight",
    "in 1947",
    "in the future",
    "during a solar eclipse",
    "while sleeping",
    "during a thunderstorm",
    "in a dream",
    "in ancient times",
    "right now",
    "after eating pizza",
    "while watching cartoons",
    "during a school assembly",
    "on a Tuesday",
    "in a parallel universe",
    "while doing homework",
    "during a cricket match",
    "in a haunted building",
    "in a parallel dimension",
    "while eating biryani",
    "during a cricket match",
    "in a haunted building",
    "in a parallel dimension",
    "while eating biryani",
    "during a cricket match",
    "in a haunted building",
    "in a parallel dimension",
    "while eating biryani"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_and_thing = random.choice(places_and_things)
    times = random.choice(times)

    headline = f"BREAKING NEWS : {subject} {action}  {place_and_thing} {times}"
    print(headline)

    choice = input("Do you want to generate another fake news? (yes/no) :").strip().lower()
    if choice == "no":
        break


   