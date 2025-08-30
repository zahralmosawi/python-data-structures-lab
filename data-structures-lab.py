# Exercise 1: List and Indexing
def manage_students():
    students = ['zahra', 'zainab', 'ali']
    first_student = students[1]
    last_student = students[2]
    print(first_student)
    print(last_student)

manage_students()

# Exercise 2: Loop and String Concatenation
def combine_foods():
    foods = ('pasta', 'noodels', 'pizza')
    meal = ''
    for food in foods: 
        meal += food + ' '
        print(meal)

combine_foods()


# Exercise 3: Slicing Tuples
def slice_foods():
    foods = ('pasta', 'noodels', 'pizza')
    last_two_foods = foods[1:3]
    print(last_two_foods)

slice_foods()


# Exercise 4: Dictionaries and String Formatting
def hometown_info():
    home_town = {
        "city" : "manama",
        "state" : 'capital',
        "population" : "727,000"
    }
    home_town_message = (f'I was born in {home_town["city"]}, {home_town["state"]} - population of {home_town["population"]}')
    print(home_town_message)

hometown_info()


# Exercise 5: Iterating Over Dictionary Items
def list_home_town_items():
    home_town = {
        "city" : "manama",
        "state" : 'capital',
        "population" : "727,000"
    }

    for key,value in home_town.items():
        home_town.items.append(f'{key} = {value}')
        
    return home_town_items

list_home_town_items()
