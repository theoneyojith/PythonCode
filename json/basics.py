import json
'''food_ratings = {"organic dog food": 2, "human food": 10}
json.dumps(food_ratings)
print(food_ratings)'''

person = {
    "name": "Yojith",
    "isTall": True,
    "hobbies": ["eating", "sleeping", "travelling"],
    "age": 20,
    "address": {
        "work": None,
        "home": ["India", "Delhi"]
    },
    "friends": [
        {
            "name": "Tate",
            "hobbies": ["eating", "sleeping", "reading"]
        },
        {
            "name": "Vikas",
            "hobbies": ["running", "swimming"]
        }
    ]
}

with open("hello_person.json", mode="w", encoding="utf-8") as write_file: 
    json.dump(person, write_file)