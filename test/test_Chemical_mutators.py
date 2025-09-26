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
        """Tests the Typical cases of set_name() on _chemical_t1 and _chemical_t3
        
        Input :
            _chemical_t1
            new_name = "Ice"
        Output :
            name = "Ice"
            
        Input :
            _chemical_t3
            new_name = "Poly-Styrene"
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
        """Tests the Unusual cases of set_name() on _chemical_u1 Instances
        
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
        """Tests the Error cases of set_name() on _chemical_t1
        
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


    def test_setprice_typical(self):
        """Tests the Typical cases of set_price() on _chemical_t1
        
        Input :
            _chemical_t1
            new_price = 100.00
        Output :
            price = 100.00
            
        Input :
            _chemical_t1
            new_price = 150.00
        Output :
            price = 150.00
        """
        
        chemical = self._chemical_t1
        chemical.set_price(100.00)
        self.assertAlmostEqual(100.00, chemical.get_price())
        
        chemical = self._chemical_t1
        chemical.set_price(150.00)
        self.assertAlmostEqual(150.00, chemical.get_price())
        
    def test_setprice_unusual(self):
        """Tests the Unusual cases of set_price() on _chemical_u1 
        
        Input :
            _chemical_u1
            new_price = 99.99
        Output :
            price = 99.99
            
        Input :
            _chemical_u1
            new_price = 100
        Output :
            price = 100
        """
        chemical = self._chemical_u1
        chemical.set_price(99.99)
        self.assertAlmostEqual(99.99 , chemical.get_price())
        
        chemical = self._chemical_u1
        chemical.set_price(100)
        self.assertAlmostEqual(100, chemical.get_price())
        
    def test_setprice_error(self):
        """Tests the Error cases of set_price() on _chemical_t1
        
        Input :
            _chemical_t1
            new_price = "100"
        Output :
            TypeError
            
        Input :
            _chemical_t1
            new_price = 0
        Output :
            ValueError
            
        Input :
            _chemical_t1
            new_price = -100.00
        Output :
            ValueError
        """
        
        chemical = self._chemical_t1
        
        with self.assertRaises(TypeError):
            chemical.set_price("100")
        
        with self.assertRaises(ValueError):
            chemical.set_price(0)
            
        with self.assertRaises(ValueError):
            chemical.set_price(-100.00)

    def test_setamount_typical(self):
        """Tests the Typical cases of set_amount() on _chemical_t1
        
        Input :
            _chemical_t1
            new_amount = 10
        Output :
            amount = 10
        """
        
        chemical = self._chemical_t1
        chemical.set_amount(10)
        self.assertEqual(10, chemical.get_amount())
        
    def test_setamount_unusual(self):
        """Tests the Unusual cases of set_amount() on _chemical_t1 
        
        Input :
            _chemical_t1
            new_amount = 99.99
        Output :
            amount = 99.99
        """
        chemical = self._chemical_u1
        chemical.set_amount(10.5)
        self.assertAlmostEqual(10.5 , chemical.get_amount())
        
    def test_setamount_error(self):
        """Tests the Error cases of set_amount() on _chemical_t1
        
        Input :
            _chemical_t1
            new_amount = "100"
        Output :
            TypeError
            
        Input :
            _chemical_t1
            new_amount = 0
        Output :
            ValueError
            
        Input :
            _chemical_t1
            new_amount = -100.00
        Output :
            ValueError
        """
        
        chemical = self._chemical_t1
        
        with self.assertRaises(TypeError):
            chemical.set_amount("10")
        
        with self.assertRaises(ValueError):
            chemical.set_amount(0)
            
        with self.assertRaises(ValueError):
            chemical.set_amount(-1)

    def test_setisliquid_typical(self):
        """Tests the Typical cases of set_is_liquid() on _chemical_t1
        
        Input :
            _chemical_t1
            is_liquid = False
        Output :
            is_liquid = False
            
        Input :
            _chemical_t1
            is_liquid = True
        Output :
            is_liquid = True
        """
        
        chemical = self._chemical_t1
        chemical.set_is_liquid(False)
        self.assertFalse(chemical.get_is_liquid())
        self.assertEqual("g", chemical.get_unit())
        
        chemical = self._chemical_t1
        chemical.set_is_liquid(True)
        self.assertTrue(chemical.get_is_liquid())
        self.assertEqual("L", chemical.get_unit())
    
    def test_setisliquid_error(self):
        """Tests the Error cases of set_is_liquid() on _chemical_t1
        
        Input :
            _chemical_t1
            is_liquid = "True"
        Output :
            TypeError
        """
        
        chemical = self._chemical_t1
        
        with self.assertRaises(TypeError):
            chemical.set_is_liquid("True")
            
    def test_addatoms_typical(self):
        """Tests the Typical cases of add_atoms() on _chemical_t1 and _chemical_t2
        
        Input :
            _chemical_t1
            element = 'H'
            amount = 1
        Output :
            atoms = { 'H' : 3, 'O' : 1}
            atom_number = 4
            
        Input :
            _chemical_t2
            element = 'O'
            amount = 1
        Output :
            atoms = { 'H' : 2, 'O' : 2}
            atom_number = 4
        """    
        chemical = self._chemical_t1
        chemical.add_atoms('H', 1)
        self.assertEqual(4, chemical.get_atom_number())
        self.assertDictEqual({ 'H' : 3, 'O' : 1}, chemical.get_atoms())
        
        chemical = self._chemical_t2
        chemical.add_atoms('O', 1)
        self.assertEqual(4, chemical.get_atom_number())
        self.assertDictEqual({ 'H' : 2, 'O' : 2}, chemical.get_atoms())
        
    def test_addatoms_unusual(self):
        """Tests the Unusual cases of add_atoms() on _chemical_t1 and _chemical_t2
        
        Input :
            _chemical_t1
            element = 'C'
            amount = 1
        Output :
            atoms = { 'H' : 2, 'O' : 1, 'C' : 1}
            atom_number = 4
            
        Input :
            _chemical_t2
            element = 'c'
            amount = 1
        Output :
            atoms = { 'H' : 2, 'O' : 1, 'C' : 1}
            atom_number = 4
        """
        chemical = self._chemical_t1
        chemical.add_atoms('C', 1)
        self.assertEqual(4, chemical.get_atom_number())
        self.assertDictEqual({ 'H' : 2, 'O' : 1, 'C' : 1}, chemical.get_atoms())
        
        chemical = self._chemical_t2
        chemical.add_atoms('c', 1)
        self.assertEqual(4, chemical.get_atom_number())
        self.assertDictEqual({ 'H' : 2, 'O' : 1, 'C' : 1}, chemical.get_atoms())
        
    def test_addatoms_error(self):
        """Tests the Error cases of add_atoms() on _chemical_t1
        
        Input :
            _chemical_t1
            element = 123
            amount = 1
        Output :
            TypeError
            
        Input :
            _chemical_t1
            element = 'O'
            amount = "1"
        Output :
            TypeError
            
        Input :
            _chemical_t1
            element = 'O'
            amount = 1.1
        Output :
            TypeError
            
        Input :
            _chemical_t1
            element = 'Cl'
            amount = 1
        Output :
            ValueError
            
        Input :
            _chemical_t1
            element = 'O'
            amount = -1
        Output :
            ValueError
            
        Input :
            _chemical_t1
            element = 'O'
            amount = 0
        Output :
            ValueError
        """
        
        chemical = self._chemical_t1
        
        with self.assertRaises(TypeError):
            chemical.add_atoms(123, 1)
            
        with self.assertRaises(TypeError):
            chemical.add_atoms('O', "1")
            
        with self.assertRaises(TypeError):
            chemical.add_atoms('O', 1.1)
        
        with self.assertRaises(ValueError):
            chemical.add_atoms('Cl', 1)
            
        with self.assertRaises(ValueError):
            chemical.add_atoms('O', -1)
            
        with self.assertRaises(ValueError):
            chemical.add_atoms('O', 0)
            
    def test_removeatoms_typical(self):
        """Tests the Typical cases of remove_atoms() on _chemical_t1
        
        Input :
            _chemical_t1
            element = 'H'
            amount = 1
        Output :
            atoms = { 'H' : 1, 'O' : 1}
            atom_number = 2
        """    
        chemical = self._chemical_t1
        chemical.remove_atoms('H', 1)
        self.assertEqual(2, chemical.get_atom_number())
        self.assertDictEqual({ 'H' : 1, 'O' : 1}, chemical.get_atoms())
        
    def test_removeatoms_unusual(self):
        """Tests the Unusual cases of remove_atoms() on _chemical_t1 and _chemical_t2
        
        Input :
            _chemical_t1
            element = 'O'
            amount = 1
        Output :
            atoms = { 'H' : 2 }
            atom_number = 2
            
        Input :
            _chemical_t2
            element = 'o'
            amount = 1
        Output :
            atoms = { 'H' : 2 }
            atom_number = 2
        """
        chemical = self._chemical_t1
        chemical.remove_atoms('O', 1)
        self.assertEqual(2, chemical.get_atom_number())
        self.assertDictEqual({ 'H' : 2 }, chemical.get_atoms())
        
        chemical = self._chemical_t2
        chemical.remove_atoms('o', 1)
        self.assertEqual(2, chemical.get_atom_number())
        self.assertDictEqual({ 'H' : 2 }, chemical.get_atoms())
        
    def test_removeatoms_error(self):
        """Tests the Error cases of remove_atoms() on _chemical_t1
        
        Input :
            _chemical_t1
            element = 123
            amount = 1
        Output :
            TypeError
            
        Input :
            _chemical_t1
            element = 'C'
            amount = "1"
        Output :
            TypeError
            
        Input :
            _chemical_t1
            element = 'C'
            amount = 1.1
        Output :
            TypeError
            
        Input :
            _chemical_t1
            element = 'Cl'
            amount = 1
        Output :
            ValueError
            
        Input :
            _chemical_t1
            element = 'C'
            amount = 1
        Output :
            ValueError
            
        Input :
            _chemical_t1
            element = 'O'
            amount = -1
        Output :
            ValueError
            
        Input :
            _chemical_t1
            element = 'O'
            amount = 0
        Output :
            ValueError
            
        Input :
            _chemical_t1
            element = 'O'
            amount = 2
        Output :
            ValueError
        """
        
        chemical = self._chemical_t1
        
        with self.assertRaises(TypeError):
            chemical.remove_atoms(123, 1)
            
        with self.assertRaises(TypeError):
            chemical.remove_atoms('C', "1")
            
        with self.assertRaises(TypeError):
            chemical.remove_atoms('C', 1.1)
        
        with self.assertRaises(ValueError):
            chemical.remove_atoms('Cl', 1)
            
        with self.assertRaises(ValueError):
            chemical.remove_atoms('C', 1)
            
        with self.assertRaises(ValueError):
            chemical.remove_atoms('O', -1)
            
        with self.assertRaises(ValueError):
            chemical.remove_atoms('O', 0)
        
        with self.assertRaises(ValueError):
            chemical.remove_atoms('O', 2)