import unittest
from sampleclass.Chemical import Chemical

class ChemicalBaseTestCase(unittest.TestCase):
    """
    Base class for Chemical Test Cases
    Implements the setUp() function that can be used by every Test Class that inherits it
    """

    def setUp(self):
        """Sets up Common instances of the Chemical class that can be used by test cases
        
        Subscript Meanings :
            t{num} = Typical Instance
            u{num} = Unusal Instance
        """
        
        # Create the Typical Instances of the Class
        self._chemical_t1 = Chemical("Water", 10.00, 1, { 'H': 2, 'O' : 1}, True)
        self._chemical_t2 = Chemical("Ice", 100.00, 100, { 'H': 2, 'O' : 1}, False)
        self._chemical_t3 = Chemical("Styrene", 50.00 , 100, { 'C': 8, 'H' : 8}, False)

        # Create the Unusual Instances of the Class
        # Default Value of is Liquid
        self._chemical_u1 = Chemical("Styrene", 50.00, 100, { 'C': 8, 'H' : 8})
        
        # Use Integer Price
        self._chemical_u2 = Chemical("Styrene", 50, 100, { 'C': 8, 'H' : 8}, False)
        
        # Use All Elements allowed
        self._chemical_u3 = Chemical("Alanine", 299.99 , 500, {  'C' : 3, 'H' : 6, 'O' : 2, 'N' : 1 }, False)
        
        # Use Float Amount
        self._chemical_u4 = Chemical("Water", 15.00, 1.5 , { 'H': 2, 'O' : 1}, True)
        
        # Use lowercase Name
        self._chemical_u5 = Chemical("styrene", 50.00, 100, { 'C': 8, 'H' : 8})