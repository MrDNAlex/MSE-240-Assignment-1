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
        """Tests the Typical cases of get_name() on _chemical_t1 and _chemical_t2
        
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
        """Tests the Unusual cases of get_name() on _chemical_u1 and _chemical_u5
        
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
        """Tests the Typical cases of get_price() on _chemical_t1 and _chemical_t2
        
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
        """Tests the Unusual cases of get_price() on _chemical_u2 and _chemical_u3
        
        Input :
            _chemical_u2
        Output :
            50
            
        Input :
            _chemical_u3
        Output :
            299.99 
        """
        chemical = self._chemical_u2
        self.assertAlmostEqual(50, chemical.get_price())
        
        chemical = self._chemical_u3
        self.assertAlmostEqual(299.99, chemical.get_price())
        
    def test_getatoms_typical(self):
        """Tests the Typical cases of get_atoms() on _chemical_t1 and _chemical_t3
        
        Input :
            _chemical_t1
        Output :
            { 'H' : 2, 'O' : 1}
            
        Input :
            _chemical_t3
        Output :
            { 'C' : 8, 'H' : 8}
        """
        chemical = self._chemical_t1
        self.assertDictEqual({ 'H' : 2, 'O' : 1}, chemical.get_atoms())
        
        chemical = self._chemical_t3
        self.assertDictEqual({ 'C' : 8, 'H' : 8}, chemical.get_atoms())
        
    def test_getatoms_unusual(self):
        """Tests the Unusual cases of get_atoms() on _chemical_u3
        
        Input :
            _chemical_u3
        Output :
            { 'C' : 3, 'H' : 6, 'O' : 2, 'N' : 1 }
        """
        chemical = self._chemical_u3
        self.assertDictEqual({ 'C' : 3, 'H' : 6, 'O' : 2, 'N' : 1 }, chemical.get_atoms())
        
    def test_getisliquid_typical(self):
        """Tests the Typical cases of get_is_liquid() on _chemical_t1 and _chemical_t2
        
        Input :
            _chemical_t1
        Output :
            True 
            
        Input :
            _chemical_t2
        Output :
            False 
        """
        chemical = self._chemical_t1
        self.assertTrue(chemical.get_is_liquid())
        
        chemical = self._chemical_t2
        self.assertFalse(chemical.get_is_liquid())
    
    def test_getmolecularweight_typical(self):
        """Tests the Typical cases of get_molecular_weight() on _chemical_t1 and _chemical_t3
        
        Input :
            _chemical_t1
        Output :
            18.02
            
        Input :
            _chemical_t3
        Output :
            104.16
        """
        chemical = self._chemical_t1
        self.assertAlmostEqual(18.02, chemical.get_molecular_weight())
        
        chemical = self._chemical_t3
        self.assertAlmostEqual(104.16, chemical.get_molecular_weight())
        
    def test_getmolecularweight_unusual(self):
        """Tests the Unusual cases of get_molecular_weight() on _chemical_u3
        
        Input :
            _chemical_u3
        Output :
            88.1
        """
        chemical = self._chemical_u3
        self.assertAlmostEqual(88.1, chemical.get_molecular_weight())
        
    def test_getatomnumber_typical(self):
        """Tests the Typical cases of get_atom_number() on _chemical_t1 and _chemical_t3
        
        Input :
            _chemical_t1
        Output :
            3
            
        Input :
            _chemical_t3
        Output :
            16
        """
        chemical = self._chemical_t1
        self.assertEqual(3, chemical.get_atom_number())
        
        chemical = self._chemical_t3
        self.assertEqual(16, chemical.get_atom_number())
        
    def test_getatomnumber_unusual(self):
        """Tests the Unusual cases of get_atom_number() on _chemical_u3
        
        Input :
            _chemical_u3
        Output :
            12
        """
        chemical = self._chemical_u3
        self.assertEqual(12, chemical.get_atom_number())
        
    def test_getunit_typical(self):
        """Tests the Typical cases of get_unit() on _chemical_t1 and _chemical_t2
        
        Input :
            _chemical_t1
        Output :
            "L"
            
        Input :
            _chemical_t2
        Output :
            "g"
        """
        chemical = self._chemical_t1
        self.assertEqual("L", chemical.get_unit())
        
        chemical = self._chemical_t2
        self.assertAlmostEqual("g", chemical.get_unit())
        
    def test_getamount_typical(self):
        """Tests the Typical cases of get_amount() on _chemical_t1 and _chemical_t2
        
        Input :
            _chemical_t1
        Output :
            1
            
        Input :
            _chemical_t2
        Output :
            100
        """
        chemical = self._chemical_t1
        self.assertAlmostEqual(1, chemical.get_amount())
        
        chemical = self._chemical_t2
        self.assertAlmostEqual(100, chemical.get_amount())
        
    def test_getamount_unusual(self):
        """Tests the Unusual cases of get_atom_number() on _chemical_u4
        
        Input :
            _chemical_u4
        Output :
            13
        """
        chemical = self._chemical_u4
        self.assertAlmostEqual(1.5, chemical.get_amount())
        
    def test_getunitprice_typical(self):
        """Tests the Typical cases of get_unit_price() on _chemical_t1 and _chemical_t3
        
        Input :
            _chemical_t1
        Output :
            10.00
            
        Input :
            _chemical_t3
        Output :
            0.5
        """
        chemical = self._chemical_t1
        self.assertAlmostEqual(10.00, chemical.get_unit_price())
        
        chemical = self._chemical_t3
        self.assertAlmostEqual(0.5, chemical.get_unit_price())
        
    def test_getunitprice_unusual(self):
        """Tests the Unusual cases of get_unit_price() on _chemical_u3
        
        Input :
            _chemical_u3
        Output :
            0.59998
        """
        chemical = self._chemical_u3
        self.assertAlmostEqual(0.59998, chemical.get_unit_price())