# Chemical.py
#
# Author: Alexandre Dufresne-Nappert
# Email: a3dufres@uwaterloo.ca
# Student ID: 20948586
#
# Definition of the Chemical Class and it's implementation

from collections.abc import Mapping
import sys

class Chemical:
    """Chemical
    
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

        Valid Unit Types :
            g = Gram
            L = Liter

        Valid Elements :
            Oxygen = 'O'
            Carbon = 'C'
            Nitrogen = 'N'
            Hydrogen = 'H'
        """
        
        # Type Checks
        if (not isinstance(name, (str))):
            raise ValueError("The name of the Chemical needs to be a String")
        
        if (not isinstance(price, (float, int))):
            raise ValueError("The price of the Chemical needs to be a Float or Integer")
        
        if (not isinstance(amount, (float, int))):
            raise ValueError("The amount of the Chemical needs to be a Float or Integer")
        
        if (not isinstance(atoms, Mapping)):
            raise ValueError("The atoms of the Chemical needs to be a Dict[String, Integer]")
        
        for k, v in atoms.items():
            if not isinstance(k, str):
                raise TypeError("atoms keys must be strings (element symbols)")
            if not isinstance(v, int):
                raise TypeError("atoms values must be integers (counts)")
            if v < 0:
                raise ValueError("atom counts must be non-negative")
        
        if (not isinstance(is_liquid, (bool))):
            raise ValueError("The is_liquid of the Chemical needs to be a Boolean")
        
        # List of Valid Elements to use
        valid_elements = ["C", "O", "H", "N"]
        
        # Range Checks
        if (price < 0):
            raise ValueError("The price of the Chemical must be positive")
        
        if (amount < 0):
            raise ValueError("The amount of the Chemical must be positive")
        
        for element in atoms.keys():
            if (element.upper() not in valid_elements):
                raise ValueError(f"The element {element} cannot be used in the Chemical class, it must be one of O, H, C, N")
        
        self._name : str = name
        self._price : float = price
        self._amount : float = amount
        self._atoms : dict[str, int] = atoms
        self._is_liquid : bool = is_liquid
        
        self._update_molecular_weight()
        self._update_atom_number()
        self._update_unit()

    def get_name(self) -> str:
        """get_name(self) -> str

        Returns the name of the Chemical
        """
        return self._name
    
    def get_price(self) -> float:
        """get_price(self) -> float

        Returns the purchase Price of the Chemical
        """
        return self._price
    
    def get_atoms(self) -> dict[str, int]:
        """get_atoms(self) -> dict[str, int]

        Returns the Dictionary of Atoms comprising the Chemical
        """
        return self._atoms
    
    def get_is_liquid(self) -> bool:
        """get_is_liquid(self) -> bool

        Returns the Chemicals state of matter if it's Liquid or Solid, True = Liquid, False = Solid
        """
        return self._is_liquid
    
    def get_molecular_weight(self) -> float:
        """get_molecular_weight(self) -> float

        Returns the Molecular Weight of the Chemical in Grams / Mole
        """
        return self._molecular_weight
    
    def get_atom_number(self) -> int:
        """get_atom_number(self) -> int

        Returns the number of atoms composing the Chemicals Structure
        """
        return self._atom_number
        
    def get_unit(self) -> str:
        """get_unit(self) -> str

        Returns the Unit Type the Chemical is stored in, based on the Value of _is_liquid. If it's True, the unit is "L" (Liters), if False, the unit is "g" (Grams)
        """
        return self._unit
        
    def get_amount(self) -> float:
        """get_amount(self) -> float

        Returns the amount of Chemical that can be bought
        """
        return self._amount
    
    def get_unit_price(self) -> float:
        """get_unit_price(self) -> float

        Returns the Unit Price of the Chemical, this is the Price of the Chemical per Amount of Units
        """
        return float(self.get_price())/float(self.get_amount())
    
    def set_name(self, new_name : str):
        """set_name(self, new_name : str)

        Sets the new name of the Chemical

        Parameters :
            new_name (str) -> The new name of the Chemical, must be a valid non-empty string
        """
        if (not isinstance(new_name, str)):
            raise TypeError("The new Name must be a String!")
        
        if (new_name.strip().__len__() == 0):
            raise ValueError("The new Name must not be Whitespace or Empty")
        
        self._name : str = new_name
    
    def set_price(self, new_price : float):
        """set_price(self, new_price : float)

        Sets the Price of the Chemical

        Parameters :
            new_price (float) -> The new price of the Chemical, must be a positive number
        """
        if (not isinstance(new_price, (float, int))):
            raise TypeError("The new Price must be a number(float or int)")
        
        if (new_price <= 0):
            raise ValueError("The new Price must be a positive number")
        
        self._price : float | int = new_price
    
    def set_amount(self, new_amount : float):
        """set_amount(self, new_amount : float)

        Sets the new amount of the Chemical is listed as

        Parameters :
            new_amount (float) -> The new amount of the Chemical
        """
        if (not isinstance(new_amount, (float, int))):
            raise TypeError("The new Amount must be a number(float or int)")
        
        if (new_amount <= 0):
            raise ValueError("The new Amount must be a positive number")
        
        self._amount : float | int = new_amount
    
    def set_is_liquid(self, is_liquid : bool):
        """set_is_liquid(self, is_liquid : bool)

        Sets if the Chemical is a Liquid or not, True = Liquid, False = Solid. This modifies the Unit of the amount being listed True = Liters (L), False = Grams (g)

        Parameters :
            is_liquid (bool) -> The new state of the _is_liquid variable, determines if the Chemical, True = Liquid, False = Solid. The Unit of amount is modified aswell True = Liters (L), False = Grams (g)
        """
        if (not isinstance(is_liquid, bool)):
            raise TypeError("The new is_liquid state must be a boolean")
        
        self._is_liquid : bool = is_liquid
        
        self._update_unit()
    
    def add_atoms(self, element : str, amount : int):
        """add_atoms(self, element : str, amount : int)

        Adds Atoms of a certain Element to the Chemicals Structure, the element must be specified by it's Atomic Symbol and the number of Atoms to add as Integer

        Parameters :
            element (str) -> The element to add to the Chemical, must be specified as the atomic symbol 
            amount (int) -> The number of Atoms to add of the specified element, must be positive and an integer

        Valid Elements :
            Oxygen = 'O'
            Carbon = 'C'
            Nitrogen = 'N'
            Hydrogen = 'H'
        """
        # Type Checks
        if (not isinstance(element, str)):
            raise TypeError("The Element must be a String")
        
        if (not isinstance(amount, int)):
            raise TypeError("The Amount must be a Integer")
        
        valid_elements : list[str] = ["C", "O", "H", "N"]
        element : str = element.upper()
        
        # Value Range Checks
        if (element not in valid_elements):
            raise ValueError(f"The element {element} cannot be used in the Chemical class, it must be one of O, H, C, N")
        
        if (amount <= 0):
            raise ValueError("The Amount being added must be positive")
        
        if (element in self._atoms):
            self._atoms[element] += amount
        else:
            self._atoms[element] = amount
            
        self._update_atom_number()
        self._update_molecular_weight()
    
    def remove_atoms(self, element : str, amount : int):
        """Removes Atoms of a certain element from the Chemical Structure

        Parameters :
            element (str) -> The element to add to the Chemical, must be specified as the atomic symbol 
            amount (str) -> The number of Atoms to add of the specified element, must be positive, an integer and less than the current number

        Valid Elements :
            Oxygen = 'O'
            Carbon = 'C'
            Nitrogen = 'N'
            Hydrogen = 'H'
        """
        # Type Checks
        if (not isinstance(element, str)):
            raise TypeError("The Element must be a String")
        
        if (not isinstance(amount, int)):
            raise TypeError("The Amount must be a Integer")
        
        valid_elements : list[str] = ["C", "O", "H", "N"]
        element : str = element.upper()
        
        # Value Range Checks
        if (element not in valid_elements):
            raise ValueError(f"The element {element} cannot be used in the Chemical class, it must be one of O, H, C, N")
        
        if (amount <= 0):
            raise ValueError("The Amount being added must be positive")
        
        if (element not in self._atoms):
            raise ValueError(f"There are no Elements : {element} to remove in the Chemical")
            
        if (self._atoms[element] - amount < 0):
            raise ValueError(f"You cannot remove more than {self._atoms[element]} from the Chemical")
        
        self._atoms[element] -= amount
        
        # Wrap in List to create a "Clone" of the list so that we can modify the dictionary
        for el in list(self._atoms.keys()):
            if (self._atoms[el] == 0):
                self._atoms.pop(el)
        
        self._update_atom_number()
        self._update_molecular_weight()

    def _update_molecular_weight(self):
        """_update_molecular_weight(self)
        
        Updates the Molecular Weight of the Chemical by recalculating the Value
        """
        molecular_weights : dict[str, float] = { 'O' : 16.00, 'H' : 1.01, 'C' : 12.01, 'N' : 14.01 }
        mw : float = 0.0
        
        for element in self._atoms.keys():
            mw += molecular_weights[element] * self._atoms[element]
        
        self._molecular_weight : float = mw
        
    def _update_atom_number(self):
        """_update_atom_number(self)
        
        Updates the Atom Numbers of the Chemical by recalculating the Value
        """
        
        atom_count : int = 0
        
        for element in self._atoms.keys():
            atom_count += self._atoms[element]
            
        self._atom_number : int = atom_count
        
    def _update_unit(self):
        """_update_unit(self)
        
        Updates the Unit of the Chemical by recalculating the Value
        """
        if (self._is_liquid):
            self._unit : str = "L"
        else:
            self._unit : str = "g"
            
    def __sizeof__(self) -> int:
        """__sizeof__(self)
        
        Returns the size of the Instance by summing up the size of each Field belonging to it
        """
        size:int  = 0
                
        size += sys.getsizeof(self._name)
        size += sys.getsizeof(self._price)
        size += sys.getsizeof(self._amount)
        size += sys.getsizeof(self._atoms)
        size += sys.getsizeof(self._atom_number)
        size += sys.getsizeof(self._molecular_weight)
        size += sys.getsizeof(self._unit)
        
        return size
