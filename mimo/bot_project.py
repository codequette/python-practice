from datetime import datetime

name = input("Hello! What is your name?: ")
print(f"Nice to meet you, {name}!")
while True:
    age_input = input("How old are you?: ")
    try:
        age = int(age_input)
        break
    except ValueError:
        print("Oops! Please enter your age as a whole number!")
created_year = 2024
current_year = datetime.now().year
bot_age = current_year - created_year
age_difference = age - bot_age
creator_name = "Stephanie"
print(f"You are {age_difference} years older than me. {creator_name} created me in {created_year}, so I'm {bot_age} years old!")
color = input("What's your favorite color?: ")
print(f"Oh, {color} is a beautiful color!")
