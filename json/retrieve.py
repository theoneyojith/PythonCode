import json
food_rating = {"organic dog food": 2, 
               "human food": 10}
json.dumps(food_rating)

person = {
    "name": "Priya",
    "isTall": True,
    "hobbies": ["reading", "cooking", "traveling"],
    "age": 8,
    "address": {
        "work": None,
        "home": ["India", "Delhi"]
    },
    "friends": [
        {
           "name": "Neha",
           "hobbies": ["dancing", "singing"]
        },
        {
            "name": "Sneha",
            "hobbies": ["painting", "cycling"]
        },
    ]
}

with open("person.json", "w") as write_file:
    json.dump(person, write_file)