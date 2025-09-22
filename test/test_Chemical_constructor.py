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
        
    def test_constructor_unusual1(self):
        """Tests the Unusual 1 Instance of the Chemical Class from the SetUp Function
        
        Input :
            Name : "Styrene"
            Price : 50.00
            Amount : 100
            Atoms : { 'C' : 8, 'H' : 8 }
            Is_Liquid : Default Value
            
        Output : 
            Success
        """
        
        chemical = self._chemical_u1
        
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
        
    def test_constructor_unusual2(self):
        """Tests the Unusual 2 Instance of the Chemical Class from the SetUp Function
        
        Input :
            Name : "Styrene"
            Price : 50 (int)
            Amount : 100
            Atoms : { 'C' : 8, 'H' : 8 }
            Is_Liquid : False
            
        Output : 
            Success
        """
        
        chemical = self._chemical_u1
        
        # Check if Successfully Built
        self.assertIsNotNone(chemical)
        
        # Check that Values are Equivalent to Expected
        self.assertEqual("Styrene" , chemical.get_name())
        self.assertEqual(50 , chemical.get_price())
        self.assertAlmostEqual(100, chemical.get_amount())
        self.assertDictEqual({ 'C' : 8, 'H' : 8 }, chemical.get_atoms())
        self.assertFalse(chemical.get_is_liquid())
        
        # Test Backcalculated values
        self.assertEqual(16, chemical.get_atom_number())
        self.assertEqual("g", chemical.get_unit())
        self.assertAlmostEqual(1.00, chemical.get_unit_price())


    def test_constructor_unusual3(self):
        """Tests the Unusual 3 Instance of the Chemical Class from the SetUp Function
        
        Input :
            Name : "Alanine"
            Price : 300.00
            Amount : 500
            Atoms : { 'C' : 3, 'H' : 6, 'O' : 2, 'N' : 1 }
            Is_Liquid : False
            
        Output : 
            Success
        """
        
        chemical = self._chemical_u1
        
        # Check if Successfully Built
        self.assertIsNotNone(chemical)
        
        # Check that Values are Equivalent to Expected
        self.assertEqual("Styrene" , chemical.get_name())
        self.assertAlmostEqual(300.00 , chemical.get_price())
        self.assertAlmostEqual(500, chemical.get_amount())
        self.assertDictEqual({ 'C' : 3, 'H' : 6, 'O' : 2, 'N' : 1 }, chemical.get_atoms())
        self.assertFalse(chemical.get_is_liquid())
        
        # Test Backcalculated values
        self.assertEqual(13, chemical.get_atom_number())
        self.assertEqual("g", chemical.get_unit())
        self.assertAlmostEqual(0.6, chemical.get_unit_price())
        
    def test_constructor_unusual4(self):
        """Tests the Unusual 4 Instance of the Chemical Class from the SetUp Function
        
        Input :
            Name : "Water"
            Price : 15.00
            Amount : 1.5 (float)
            Atoms : { 'H' : 2, 'O' : 1 }
            Is_Liquid : True
            
        Output : 
            Success
        """
        
        chemical = self._chemical_u1
        
        # Check if Successfully Built
        self.assertIsNotNone(chemical)
        
        # Check that Values are Equivalent to Expected
        self.assertEqual("Water" , chemical.get_name())
        self.assertAlmostEqual(15.00 , chemical.get_price())
        self.assertAlmostEqual(1.5 , chemical.get_amount())
        self.assertDictEqual({ 'H' : 2, 'O' : 1 }, chemical.get_atoms())
        self.assertTrue(chemical.get_is_liquid())
        
        # Test Backcalculated values
        self.assertEqual(3, chemical.get_atom_number())
        self.assertEqual("L", chemical.get_unit())
        self.assertAlmostEqual(10, chemical.get_unit_price())