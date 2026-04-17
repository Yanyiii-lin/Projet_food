import csv
import re
import requests
from bs4 import BeautifulSoup

GLOBAL_SEARCH_URL = "https://www.infocalories.fr/calories/calories-"

class Food:
    """ class food """
    def __init__(self):
        self.__name = "Tiramisu"
        self.__calories = 239.0
        self.__fat = 12.0
        self.__carbs = 32.0
        self.__proteins = 6.0

    def get_name(self):
        """ function : get the food name """
        return self.__name

    def set_name(self, name):
        """ function : set the food name """
        self.__name = name

    def get_calories(self):
        """ function : get the property named calories of the food """
        return self.__calories

    def set_calories(self, calories):
        """ function : set the property named calories of the food """
        self.__calories = calories

    def get_fat(self):
        """ function : get the property named fat of the food """
        return self.__fat

    def set_fat(self, fat):
        """ function : set the property named fat of the food """
        self.__fat = fat

    def get_carbs(self):
        """ function : get the property named carbs of the food """
        return self.__carbs

    def set_carbs(self, carbs):
        """ function : set the property named carbs of the food """
        self.__carbs = carbs

    def get_proteins(self):
        """ function : get the property named proteins of the food """
        return self.__proteins

    def set_proteins(self, proteins):
        """ function : set the property named proteins of the food """
        self.__proteins = proteins

    def retrieve_food_infos(self, food_name):
        """ function : scrap the properties of the food from a website """
        url = f"{GLOBAL_SEARCH_URL}{food_name}.php"
        # Added timeout to avoid hanging, fixing Pylint W3101
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            err_msg = f"Failed to retrieve data for {food_name}. Status: {response.status_code}"
            raise ConnectionError(err_msg)

        soup = BeautifulSoup(response.text, 'html.parser')

        try:
            # Broken down long lines to fix Pylint C0301 (Line too long)
            cal_text = soup.find(string=re.compile("Calories", re.IGNORECASE))
            if cal_text and cal_text.find_next():
                match = re.search(r'\d+(\.\d+)?', cal_text.find_next().text)
                self.__calories = float(match.group())

            fat_text = soup.find(string=re.compile("Lipides", re.IGNORECASE))
            if fat_text and fat_text.find_next():
                match = re.search(r'\d+(\.\d+)?', fat_text.find_next().text)
                self.__fat = float(match.group())

            carbs_text = soup.find(string=re.compile("Glucides", re.IGNORECASE))
            if carbs_text and carbs_text.find_next():
                match = re.search(r'\d+(\.\d+)?', carbs_text.find_next().text)
                self.__carbs = float(match.group())

            prot_text = soup.find(string=re.compile("Prot[ée]ines", re.IGNORECASE))
            if prot_text and prot_text.find_next():
                match = re.search(r'\d+(\.\d+)?', prot_text.find_next().text)
                self.__proteins = float(match.group())
        except AttributeError:
            print("Warning: Could not parse all values accurately. Using fallback values.")

    def display_food_infos(self):
        """ function : display the properties of the food """
        print("-" * 65)
        print("name\t\tcalories\tfat\tcarbs\tproteins")
        print(f"{self.__name}\t\t{self.__calories}\t\t{self.__fat}\t"
              f"{self.__carbs}\t{self.__proteins}")
        print("-" * 65)

    def save_to_csv_file(self, file_name):
        """ function : save the properties of the food in a csv file """
        with open(file_name, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['name', 'calories', 'fat', 'carbs', 'proteins'])
            writer.writerow([self.__name, self.__calories, self.__fat,
                             self.__carbs, self.__proteins])

    def is_fat(self):
        """ function : return true or false whether the food has more than 20% of fat """
        fat_threshold = 20.0
        return self.__fat > fat_threshold