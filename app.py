import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding="utf8")

## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)
print(data[0])


# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.
def I_choose_you(language_choice):
    for pokemon in data:
        if language_choice in pokemon["name"]:
            print(pokemon["name"][language_choice])

# Add a language choice feature and print the pokemons name based on the user input
def languages():
    for language in data:
        print("english, chinese, or japanese?: ")
language_choice = input("english, chinese, or japanese?: ")
if language_choice == "english":
    languages = "english"
elif language_choice == "chinese":
    languages = "chinese"
elif language_choice == "japanese":
    languages = "japanese"
I_choose_you(languages)


# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user
element = []

<<<<<<< HEAD
moves = open("./moves.json", encoding = "utf8")
data_1= json.load(moves)

def pokemon_search():
   found2 = []
   search = input("what pokemon are you looking for?:").lower()

   for pokemon in data:
      if search in pokemon["name"][language_choice].lower():
         found2.append(pokemon["name"][language_choice])

   if len(found2) > 0:
      print(found2)
   else:
      print("not found")
=======
def poke_type():
    for type in data:
        print("Choose your type: ")
types = input("Choose your type: ")
>>>>>>> e5860ad3a4aba20f6904a2440178d2142b7a6851

#im so freakin confused
#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 
def all_pokemon():
   found = []
   find = input("what pokemon are you looking for?:").lower()

   for pokemon in data:
      if find in pokemon["name"][language_choice].lower():
         found.append(pokemon["name"][language_choice])

   if len(found) > 0:
      print(found)
   else:
      print("not found")


#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!
def pokemon_moves():
   moves = input("search for a pokemon:").lower()
   pokemon_types = []

   for pokemon in data:
      if moves == pokemon["name"][language_choice].lower():
         pokemon_types = pokemon["type"]

   if pokemon_types == 0:
      print("pokemon not found")
      return

   found_moves = []

   for move in data_1:
      if move["type"].lower() in [t.lower() for t in pokemon_types]:
         found_moves.append(move["ename"])

   if found_moves > 0:
      print("Moves this Pokemon could learn:", found_moves)
   else:
      print("No moves found for this Pokemon's types.")
      
all_pokemon()
pokemon_search()
pokemon_moves()

