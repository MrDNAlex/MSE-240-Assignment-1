# test_sampleclass_mutators
#
# Author: Alexandre Dufresne-Nappert
# Email: a3dufres@uwaterloo.ca
# Student ID: 20948586
#
# Unit tests for the Mutator Methods / Functions of the Chemical Class

import unittest
from test import ChemicalBaseTestCase
from sampleclass.Chemical import Chemical

class TestSampleClassMutators(ChemicalBaseTestCase):


    def test_setname_typical(self):
        """Tests the set_name() function on _chemical_t1 and _chemical_t3
        
        Input :
            _chemical_t1
            new_name = "Ice"
        Output :
            name = "Ice"
            
        Input :
            _chemical_t3
            new_name = "Poly-Styrene
        Output :
            name = "Poly-Styrene"
        """
        
        chemical = self._chemical_t1
        chemical.set_name("Ice")
        self.assertEqual("Ice", chemical.get_name())
        
        chemical = self._chemical_t3
        chemical.set_name("Poly-Styrene")
        self.assertEqual("Poly-Styrene", chemical.get_name())
        
    def test_setname_unusual(self):
        """Tests the set_name() function on _chemical_u1 Instances
        
        Input :
            _chemical_u1
            new_name = "stryene"
        Output :
            name = "styrene"
        """
        chemical = self._chemical_u1
        chemical.set_name("styrene")
        self.assertEqual("styrene", chemical.get_name())
        
    def test_setname_error(self):
        """Tests the set_name() function on _chemical_t1
        
        Input :
            _chemical_t1
            new_name = 12345
        Output :
            ValueError
            
        Input :
            _chemical_t1
            new_name = ""
        Output :
            ValueError
            
        Input :
            _chemical_t1
            new_name = " "
        Output :
            ValueError
        """
        
        chemical = self._chemical_t1
        
        with self.assertRaises(TypeError):
            chemical.set_name(12345)
        
        with self.assertRaises(ValueError):
            chemical.set_name("")
            
        with self.assertRaises(ValueError):
            chemical.set_name(" ")


    #TODO: comment
    def test_setname_typical1(self):
        sc = self._sc_typical1
        self.assertEqual(sc.get_name(), "name")
        sc.set_name("new name")
        self.assertEqual(sc.get_name(), "new name")


    #TODO: comment
    def test_setprice_typical1(self):
        sc = self._sc_typical1
        self.assertAlmostEqual(sc.get_price(), 1)
        sc.set_price(9.99)
        self.assertAlmostEqual(sc.get_price(), 9.99)


    #TODO: complete the test cases for the mutators