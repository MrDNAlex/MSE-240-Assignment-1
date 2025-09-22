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

    def test_getname_typical1(self):
        """Tests the get_name() function on _chemical_t1
        
        Input :
            _chemical_t1
            
        Output :
            "Water"    
        """
        
        chemical = self._chemical_t1
        self.assertEqual("Water", chemical.get_name())
        
    def test_getname_typical2(self):
        """Tests the get_name() function on _chemical_t2
        
        Input :
            _chemical_t2
            
        Output :
            "Ice"    
        """
        
        chemical = self._chemical_t2
        self.assertEqual("Ice", chemical.get_name())
    
    def test_getname_unusual1(self):
        """Tests the get_name() function on _chemical_u1
        
        Input :
            _chemical_u3
            
        Output :
            "Alanine" 
        """
        chemical = self._chemical_u3
        self.assertEqual("Alanine", chemical.get_name())
        
    def test_getname_unusual2(self):
        """Tests the get_name() function on _chemical_u5
        
        Input :
            _chemical_u5
            
        Output :
            "Alanine" 
        """
        chemical = self._chemical_u3
        self.assertEqual("Alanine", chemical.get_name())










    #TODO: comment
    def test_getname_typical1(self):
        sc = self._sc_typical1
        self.assertEqual(sc.get_name(), "name")


    #TODO: comment
    def test_getprice_typical1(self):
        sc = self._sc_typical1
        self.assertAlmostEqual(sc.get_price(), 1)


    #TODO: complete the test cases for the accessors