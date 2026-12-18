import json

moves = open("./moves.json", encoding = "utf8")
data_1 = json.load(moves)
moves.close()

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

