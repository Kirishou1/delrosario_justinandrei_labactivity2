import unittest
from unittest.mock import patch
import src # This imports your newly renamed products.py file

class TestProducts(unittest.TestCase):

    # Test 1: Buying something that is not in the list
    @patch('builtins.input', side_effect=['e'])
    def test_invalid_item(self, mock_input):
        result = src.total('pizza', 0)
        
        # Expect the total to remain 0
        self.assertEqual(result, 0)
    

    # Test 2: Buying multiple items
    @patch('builtins.input', side_effect=['banana', 'orange', 'e'])
    def test_multiple_items(self, mock_input):
        result = src.total('apple', 0)
        
        # 15 + 90 + 20 = 125
        self.assertEqual(result, 125)

    # Test 3: Buying a single item
    @patch('builtins.input', side_effect=['e']) 
    def test_single_item(self, mock_input):
        result = src.total('apple', 0)
        
        # We expect the total to be 15
        self.assertEqual(result, 15)
if __name__ == '__main__':
    unittest.main()