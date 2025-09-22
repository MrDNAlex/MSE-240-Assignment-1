# Chemical.py
#
# Author: Alexandre Dufresne-Nappert
# Email: a3dufres@uwaterloo.ca
# Student ID: 20948586
#

class Chemical:
    """ Chemical
    
    Represents a Chemical on a store listing, has a name, price and other relevant info about the chemical to purchase
    """

    def __init__(self, name : str, price : float, amount : float, atoms : dict[str, int], is_liquid : bool = False):
        """Creates a new instance of a Chemical for a listing on the Store

        Parameters:
            name (str) -> The name of the listed Chemical
            price (float) -> The price of the listed Chemical
            amount (float) -> The amount of the unit of Chemical that is listed, is the value associated with the unit
            atoms (dict[str, int]) -> The Atoms comprising the Chemical, stores the Chemicals Atomic Symbol as the key and the number of atoms as the value, Default Value is a Chemical consisting of Oxygen
            
        Optional Parameters :
            is_liquid (bool) = False -> Indicates if the Chemical is a Liquid or Solid, True = Liquid, False = Solid, This determines the Unit of the Amount being listed, True = Liter (L), False = Gram (g),  Default Value is False

        Default / Automatic Parameters :
            _molecular_weight (float) -> The Molecular Weight of the Chemical in grams / mole, calculated from the _atoms dictionary
            _atom_number (int) -> The number of atoms present in the Chemical, this is the sum of all atoms present in the _atoms dictionary
            _unit (str) -> The unit of measurement for the amount of the Chemical listed, can be in Grams (g) or Liters (L) is determined by _is_liquid

        Valid Unit Denominations :
            m = milli
            u = micro
            n = nano
            k = kilo

        Valid Unit Types :
            g = Gram
            L = Liter
            mol = Moles

        Valid Elements :
            Oxygen = 'O'
            Carbon = 'C'
            Nitrogen = 'N'
            Hydrogen = 'H'
        """
        #TODO: Stub - this should be implemented *after* your tests
        pass

    def get_name(self) -> str:
        """get_name(self)

        Returns the name of the Chemical
        """
        #TODO: Stub - this should be implemented *after* your tests
        return ""
    

    def set_name(self, name : str):
        """set_name(self, new_name : str)

        Sets the new name of the Chemical

        Parameters :
            new_name (str) -> The new name of the Chemical, must be a valid non-empty string
        """
        #TODO: Stub - this should be implemented *after* your tests
        pass
    
    def get_price(self) -> float:
        """get_price(self)

        Returns the purchase Price of the Chemical
        """
        #TODO: Stub - this should be implemented *after* your tests
        return -1.0
    

    def set_price(self, price : float):
        """set_price(self, new_price : float)

        Sets the Price of the Chemical

        Parameters :
            new_price (float) -> The new price of the Chemical, must be a positive number
        """
        #TODO: Stub - this should be implemented *after* your tests
        pass
    
    def get_is_liquid(self) -> bool:
        """"""
        pass
    
    def get_atoms(self) -> dict[str, int]:
        """"""
        pass
    
    def get_molecular_weight(self) -> float:
        """"""
        pass
    
    def get_atom_number(self) -> int:
        """"""
        pass
    
    def get_unit(self) -> str:
        """"""
        pass
    
    def get_amount(self) -> float:
        """"""
        pass
    
    def get_unit_price(self) -> float:
        """"""
        pass
    
    def set_amount(self, new_amount : float):
        """"""
        pass
    
    def set_is_liquid(self, is_liquid : bool):
        """"""
        pass
    
    def add_atom(self, element : str, amount : int):
        """"""
        pass
    
    def remove_atom(self, element : str, amount : int):
        """"""
        pass
    