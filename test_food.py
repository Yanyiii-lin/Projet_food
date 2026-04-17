import unittest
import os
from food import Food

class TestFood(unittest.TestCase):
    """ class test food """

    def test_get_name(self):
        """ test_get_name """
        print('test_get_name')
        food_one = Food()
        food_two = Food()

        food_two.set_name('coconut')

        # Note: Since __init__ sets default name to "Tiramisu", 
        # food_one.get_name() should be "Tiramisu", not None.
        self.assertEqual(food_one.get_name(), 'Tiramisu')
        self.assertEqual(food_two.get_name(), 'coconut')

    def test_is_fat(self):
        """ test_is_fat with 3 different foods/conditions """
        print('test_is_fat')
        food = Food()
        
        # Case 1: Fat > 20
        food.set_fat(25.0)
        self.assertTrue(food.is_fat())
        
        # Case 2: Fat < 20
        food.set_fat(15.0)
        self.assertFalse(food.is_fat())
        
        # Case 3: Fat == 20 (Should be False since requirement is "more than")
        food.set_fat(20.0)
        self.assertFalse(food.is_fat())

    def test_setters_and_getters(self):
        """ test setting and getting other properties """
        print('test_setters_and_getters')
        food = Food()
        food.set_calories(350.0)
        self.assertEqual(food.get_calories(), 350.0)
        
        food.set_proteins(15.5)
        self.assertEqual(food.get_proteins(), 15.5)

    def test_csv_creation(self):
        """ test if csv file is correctly generated """
        print('test_csv_creation')
        food = Food()
        test_filename = "test_food_infos.csv"
        
        food.save_to_csv_file(test_filename)
        self.assertTrue(os.path.exists(test_filename))
        
        # Clean up the test file after checking
        if os.path.exists(test_filename):
            os.remove(test_filename)

if __name__ == '__main__':
    unittest.main()