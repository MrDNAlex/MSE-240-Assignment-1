# test_sampleclass_accessors
#
# Author: Alexandre Dufresne-Nappert
# Email: a3dufres@uwaterloo.ca
# Student ID: 20948586
#
# Unit tests for the Accessor Methods / Functions of the Chemical Class


import unittest
from test import SampleClassBaseTestCase
from sampleclass.Chemical import SampleClass


class TestSampleClassAccessors(SampleClassBaseTestCase):

    #TODO: comment
    def test_getname_typical1(self):
        sc = self._sc_typical1
        self.assertEqual(sc.get_name(), "name")


    #TODO: comment
    def test_getprice_typical1(self):
        sc = self._sc_typical1
        self.assertAlmostEqual(sc.get_price(), 1)


    #TODO: complete the test cases for the accessors