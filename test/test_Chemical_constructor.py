# test_Chemical_constructor
#
# Author: Alexandre Dufresne-Nappert
# Email: a3dufres@uwaterloo.ca
# Student ID: 20948586
#
# Unit tests for the Chemical Classes Constructor

import unittest
from test import ChemicalBaseTestCase
from sampleclass.Chemical import Chemical

class TestSampleClassConstructor(ChemicalBaseTestCase):

    def test_constructor_typical1(self):
        """Tests the Typical 1 Instance of the Chemical Class from the SetUp Function
        
        Input :
            Name : "Water"
            Price : 10.00
            Amount : 1
            Atoms : { 'H' : 2, 'O' : 1 }
            Is_Liquid : True
            
        Output : 
            Success
        """
        
        chemical = self._chemical_t1
        
        # Check if Successfully Built
        self.assertIsNotNone(chemical)
        
        # Check that Values are Equivalent to Expected
        self.assertEqual("Water" , chemical.get_name())
        self.assertAlmostEqual(10.00 , chemical.get_price())
        self.assertAlmostEqual(1, chemical.get_amount())
        self.assertDictEqual({ 'H' : 2, 'O' : 1 }, chemical.get_atoms())
        self.assertTrue(chemical.get_is_liquid())
        
        # Test Backcalculated values
        self.assertEqual(3, chemical.get_atom_number())
        self.assertEqual("L", chemical.get_unit())
        self.assertAlmostEqual(10.00, chemical.get_unit_price())
        
        
    def test_constructor_typical2(self):
        """Tests the Typical 2 Instance of the Chemical Class from the SetUp Function
        
        Input :
            Name : "Ice"
            Price : 100.00
            Amount : 100
            Atoms : { 'H' : 2, 'O' : 1 }
            Is_Liquid : False
            
        Output : 
            Success
        """
        
        chemical = self._chemical_t2
        
        # Check if Successfully Built
        self.assertIsNotNone(chemical)
        
        # Check that Values are Equivalent to Expected
        self.assertEqual("Water" , chemical.get_name())
        self.assertAlmostEqual(100.00 , chemical.get_price())
        self.assertAlmostEqual(100, chemical.get_amount())
        self.assertDictEqual({ 'H' : 2, 'O' : 1 }, chemical.get_atoms())
        self.assertFalse(chemical.get_is_liquid())
        
        # Test Backcalculated values
        self.assertEqual(3, chemical.get_atom_number())
        self.assertEqual("g", chemical.get_unit())
        self.assertAlmostEqual(1.00, chemical.get_unit_price())

    def test_constructor_typical3(self):
        """Tests the Typical 3 Instance of the Chemical Class from the SetUp Function
        
        Input :
            Name : "Styrene"
            Price : 50.00
            Amount : 100
            Atoms : { 'C' : 8, 'H' : 8 }
            Is_Liquid : False
            
        Output : 
            Success
        """
        
        chemical = self._chemical_t3
        
        # Check if Successfully Built
        self.assertIsNotNone(chemical)
        
        # Check that Values are Equivalent to Expected
        self.assertEqual("Styrene" , chemical.get_name())
        self.assertAlmostEqual(50.00 , chemical.get_price())
        self.assertAlmostEqual(100, chemical.get_amount())
        self.assertDictEqual({ 'C' : 8, 'H' : 8 }, chemical.get_atoms())
        self.assertFalse(chemical.get_is_liquid())
        
        # Test Backcalculated values
        self.assertEqual(16, chemical.get_atom_number())
        self.assertEqual("g", chemical.get_unit())
        self.assertAlmostEqual(1.00, chemical.get_unit_price())
