# test_sampleclass_accessors
#
# Author: Alexandre Dufresne-Nappert
# Email: a3dufres@uwaterloo.ca
# Student ID: 20948586
#
# Unit tests for the Accessor Methods / Functions of the Chemical Class

import unittest
from test import ChemicalBaseTestCase
from sampleclass.Chemical import Chemical

class TestSampleClassAccessors(ChemicalBaseTestCase):

    def test_getname_typical(self):
        """Tests the get_name() function on _chemical_t1 and _chemical_t2
        
        Input :
            _chemical_t1
        Output :
            "Water"   
            
        Input :
            _chemical_t2
        Output :
            "Ice" 
        """
        chemical = self._chemical_t1
        self.assertEqual("Water", chemical.get_name())
        
        chemical = self._chemical_t2
        self.assertEqual("Ice", chemical.get_name())
        
    def test_getname_unusual(self):
        """Tests the get_name() function on _chemical_u1 and _chemical_u5
        
        Input :
            _chemical_u3
        Output :
            "Alanine" 
            
        Input :
            _chemical_u5
        Output :
            "styrene" 
        """
        chemical = self._chemical_u3
        self.assertEqual("Alanine", chemical.get_name())
        
        chemical = self._chemical_u5
        self.assertEqual("styrene", chemical.get_name())
    
    def test_getprice_typical(self):
        """Tests the get_price() function on _chemical_t1 and _chemical_t2
        
        Input :
            _chemical_t1
        Output :
            10.00   
            
        Input :
            _chemical_t2
        Output :
            100.00 
        """
        chemical = self._chemical_t1
        self.assertAlmostEqual(10.00, chemical.get_price())
        
        chemical = self._chemical_t2
        self.assertAlmostEqual(100.00, chemical.get_price())
        
    def test_getprice_unusual(self):
        """Tests the get_price() function on _chemical_u2 and _chemical_u3
        
        Input :
            _chemical_u2
        Output :
            50
            
        Input :
            _chemical_u3
        Output :
            299.99 
        """
        chemical = self._chemical_u3
        self.assertAlmostEqual(50, chemical.get_price())
        
        chemical = self._chemical_u3
        self.assertAlmostEqual(299.99, chemical.get_price())
