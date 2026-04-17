from food import Food
import argparse
import sys
from food import Food

print("Running script...")

parser = argparse.ArgumentParser("Food Informations")
# Changed default to tiramisu to fit your needs
parser.add_argument('-f', '--food', help="your food name", default='tiramisu')

# use the parser to get all the needed arguments
args = parser.parse_args()
food_name_input = args.food

# retrieve and display food infos
my_food = Food()
my_food.set_name(food_name_input)

try:
    my_food.retrieve_food_infos(food_name_input)
except Exception as e:
    print(f"Error fetching data: {e}")
    sys.exit(1)

my_food.display_food_infos()

# save the displayed infos to a csv file
csv_filename = f"{food_name_input}_infos.csv"
my_food.save_to_csv_file(csv_filename)
print(f"\nSuccess! Data has been saved to '{csv_filename}'.")