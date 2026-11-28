# The list of adoptable dogs.
# Each dog is a dictionary with the same keys.
# "id" is used in the dog's profile URL, for example /dogs/bella.
# "age_group" is Puppy (under 1 year), Adult (1 to 7 years), or Senior (8 years and older).
# "photo" is the file name inside static/images/dogs.
# "photo_position" sets which part of the photo shows when it is cropped
# (first number = left/right, second number = up/down).

DOGS = [
    {
        "id": "bella",
        "name": "Bella",
        "breed": "Labrador retriever",
        "age": "3 years",
        "age_group": "Adult",
        "size": "Large",
        "sex": "Female",
        "photo": "bella.jpg",
        "photo_position": "50% 50%",
        "description": (
            "Bella loves fetch and brings her tennis ball to anyone who sits down. In her previous home, she lived with two kids and another dog and got along with both. She has not been tested with cats. She has high energy and needs a daily walk or run. She is house-trained."
        ),
    },
    {
        "id": "max",
        "name": "Max",
        "breed": "Labrador retriever",
        "age": "10 years",
        "age_group": "Senior",
        "size": "Large",
        "sex": "Male",
        "photo": "max.jpg",
        "photo_position": "50% 50%",
        "description": (
            "Max is a calm senior who spends most of the day napping near people. He is good with kids and other dogs, and he lived with a cat in his previous home. He has low energy and enjoys short, slow walks. He is house-trained."
        ),
    },
    {
        "id": "hazel",
        "name": "Hazel",
        "breed": "Labrador retriever mix",
        "age": "2 years",
        "age_group": "Adult",
        "size": "Large",
        "sex": "Female",
        "photo": "hazel.jpg",
        "photo_position": "50% 20%",
        "description": (
            "Hazel is friendly with everyone she meets and likes to lean against people for attention. She is good with kids and plays well with other dogs. She chases cats, so she needs a home without them. She has high energy and is still learning house-training."
        ),
    },
    {
        "id": "milo",
        "name": "Milo",
        "breed": "Golden retriever",
        "age": "4 months",
        "age_group": "Puppy",
        "size": "Medium",
        "sex": "Male",
        "photo": "milo.jpg",
        "photo_position": "50% 30%",
        "description": (
            "Milo is a puppy who is curious about everything and learning basic commands. He is good with kids and other dogs and has been introduced to a cat without problems. He has high energy, like most puppies, and needs training and supervision. He is working on house-training."
        ),
    },
    {
        "id": "rosie",
        "name": "Rosie",
        "breed": "Beagle",
        "age": "2 years",
        "age_group": "Adult",
        "size": "Medium",
        "sex": "Female",
        "photo": "rosie.jpg",
        "photo_position": "40% 45%",
        "description": (
            "Rosie follows her nose on walks and needs a secure leash or fenced yard. She is good with kids and other dogs. She has not been tested with cats. She has medium energy and is house-trained."
        ),
    },
    {
        "id": "penny",
        "name": "Penny",
        "breed": "Pit bull terrier mix",
        "age": "5 years",
        "age_group": "Adult",
        "size": "Medium",
        "sex": "Female",
        "photo": "penny.jpg",
        "photo_position": "50% 22%",
        "description": (
            "Penny is affectionate and likes to sit next to people on the couch. She is good with older kids. She prefers to be the only dog in the home and has not been tested with cats. She has medium energy and is house-trained."
        ),
    },
    {
        "id": "duke",
        "name": "Duke",
        "breed": "German shepherd",
        "age": "6 years",
        "age_group": "Adult",
        "size": "Large",
        "sex": "Male",
        "photo": "duke.jpg",
        "photo_position": "55% 35%",
        "description": (
            "Duke is loyal and learns commands quickly. He is good with older kids and with calm dogs. He has not been tested with cats. He has medium to high energy and needs daily exercise. He is house-trained."
        ),
    },
    {
        "id": "bear",
        "name": "Bear",
        "breed": "Siberian husky",
        "age": "3 years",
        "age_group": "Adult",
        "size": "Large",
        "sex": "Male",
        "photo": "bear.jpg",
        "photo_position": "50% 30%",
        "description": (
            "Bear is playful and talks with howls and grumbles. He is good with kids and other dogs. He should not live with cats. He has very high energy and needs a lot of exercise and a secure fence, since huskies can escape. He is house-trained."
        ),
    },
    {
        "id": "gus",
        "name": "Gus",
        "breed": "Boxer",
        "age": "12 years",
        "age_group": "Senior",
        "size": "Large",
        "sex": "Male",
        "photo": "gus.jpg",
        "photo_position": "50% 25%",
        "description": (
            "Gus is a gentle senior who likes soft beds and short walks. He is good with kids, other dogs and cats. He has low energy. He is house-trained."
        ),
    },
    {
        "id": "daisy",
        "name": "Daisy",
        "breed": "Dachshund",
        "age": "1 year",
        "age_group": "Adult",
        "size": "Small",
        "sex": "Female",
        "photo": "daisy.jpg",
        "photo_position": "60% 50%",
        "description": (
            "Daisy is confident and loves to burrow under blankets. She is good with older kids and other small dogs. She lived with a cat in her previous home. She has medium energy and is still learning house-training."
        ),
    },
    {
        "id": "chico",
        "name": "Chico",
        "breed": "Chihuahua",
        "age": "4 years",
        "age_group": "Adult",
        "size": "Small",
        "sex": "Male",
        "photo": "chico.jpg",
        "photo_position": "62% 50%",
        "description": (
            "Chico bonds closely with one or two people and is shy with strangers at first. He does best in a home with adults or older kids. He gets along with calm dogs and with cats. He has low to medium energy and is house-trained."
        ),
    },
    {
        "id": "lola",
        "name": "Lola",
        "breed": "Shih Tzu",
        "age": "7 years",
        "age_group": "Adult",
        "size": "Small",
        "sex": "Female",
        "photo": "lola.jpg",
        "photo_position": "50% 50%",
        "description": (
            "Lola is gentle and enjoys being brushed and held. She is good with kids, other dogs and cats. She has low energy and is house-trained."
        ),
    },
]

# The breeds shown in the Breed filter, in alphabetical order.
# Poodle has no dogs right now, which is how adopters reach the
# "No matches" view.
BREEDS = [
    "Beagle",
    "Boxer",
    "Chihuahua",
    "Dachshund",
    "German shepherd",
    "Golden retriever",
    "Labrador retriever",
    "Labrador retriever mix",
    "Pit bull terrier mix",
    "Poodle",
    "Shih Tzu",
    "Siberian husky",
]

# The age groups shown in the Age filter, youngest first
AGE_GROUPS = ["Puppy", "Adult", "Senior"]

# The sizes shown in the Size filter, smallest first
SIZES = ["Small", "Medium", "Large"]
