[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/tRNINmVm)
# A1-template

Name: Alexandre Dufresne-Nappert
Email: a3dufres@uwaterloo.ca
Student number: 20948586

# Class Description

For this assignment, I will design a Class that represents a `Chemical` that could be sold a website such as Sigma Aldrich. The class represents an equivalent chemical listing providing info about the chemicals molecule such as it's common IUPAC Name , the listed chemical price Price, Whether it's in a Liquid state or not, the Dictionary of atoms making the chemical, denoted by it's Atomic Symbol as the key and Number of Atoms of that element as the Value, it's molecular weight, the solvent the chemical is suspended in, the unit and the amount of chemical. For simplicities sake the Atoms that can consistent the Chemical will be a limited set of organic elements such as Oxygen, Nitrogen, Carbon, Hydrogen.


## Attributes
----
### Fields
---
The fields / variables that belong to the Chemicals Class, is organized by `Name : ReturnType | Description`
#### `_name` : Str
----
The name of the listed Chemical

#### `_price` : Float
----
The price of the listed Chemical

#### `_is_liquid` : Bool
----
Indicates if the Chemical is a Liquid or Solid, True : Liquid, False : Solid

#### `_atoms` : Dict(Str, Int)
----
The Atoms comprising the Chemical, stores the Chemicals Atomic Symbol as the key and the number of atoms as the value

#### `_molecular_weight` : Float
----
The Molecular Weight of the Chemical in grams / mole, calculated from the _atoms dictionary

#### `_atom_number` : Int
----
The number of atoms present in the Chemical, this is the sum of all atoms present in the _atoms dictionary

#### `_unit` : Str
----
The unit of measurement for the amount of the Chemical listed, can be a denomination of Grams or Liters

#### `_amount` : Float
-----
The amount of the unit of Chemical that is listed, is the value associated with the unit

### Methods
-----
The methods associated with the Chemicals Class, is organized by `Name(Parameters) : ReturnType | Description`

#### `__init__(self, name : str, price : float, unit : str, amount : float, atoms : dict[str, int], is_liquid : bool = False)` : Chemical
-----
```
Creates a new instance of a Chemical for a listing on the Store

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
```

#### `get_name(self)` : Str
----
```
get_name(self) -> str

Returns the name of the Chemical
```

#### `get_price(self)` : Float
----
```
get_price(self) -> float

Returns the price of the Chemical
```

#### `get_atoms(self)` : Dict(Str, Int)
----
```
get_atoms(self) -> dict[str, int]

Returns the Dictionary of Atoms comprising the Chemical
```

#### `get_is_liquid(self)` : Bool
----
```
get_is_liquid(self) -> bool

Returns the Chemicals state of matter if it's Liquid or Solid, True = Liquid, False = Solid
```

#### `get_molecular_weight(self)` : Float
----
```
get_molecular_weight(self) -> float

Returns the Molecular Weight of the Chemical in Grams / Mole
```

#### `get_atom_number(self)` : Int
----
```
get_atom_number(self) -> int

Returns the number of atoms composing the Chemicals Structure
```

#### `get_unit(self)` : Str
----
```
get_unit(self) -> str

Returns the Unit Type the Chemical is stored in, based on the Value of _is_liquid. If it's True, the unit is "L" (Liters), if False, the unit is "g" (Grams)
```

#### `get_amount(self)` : Float
----
```
get_amount(self) -> float

Returns the amount of Chemical that can be bought 
```

#### `get_unit_price(self)` : Float
----
```
get_unit_price(self) -> float

Returns the Unit Price of the Chemical, this is the Price of the Chemical per Amount of Units
```

#### `set_name(self, new_name : Str)` : None
----
```
set_name(self, new_name : str)

Sets the new name of the Chemical

Parameters :
	new_name (str) -> The new name of the Chemical, must be a valid non-empty string
```

#### `set_price(self, new_price : Float)` : None
----
```
set_price(self, new_price : float)

Sets the Price of the Chemical

Parameters :
	new_price (float) -> The new price of the Chemical, must be a positive number
```

#### `set_amount(self, new_amount : float)` : None
----
```
set_amount(self, new_amount : float)

Sets the new amount of the Chemical is listed as

Parameters :
	new_amount (float) -> The new amount of the Chemical 
```

#### `set_is_liquid(self, is_liquid : bool)` : None
----
```
set_is_liquid(self, is_liquid : bool)

Sets if the Chemical is a Liquid or not, True = Liquid, False = Solid. This modifies the Unit of the amount being listed True = Liters (L), False = Grams (g)

Parameters :
	is_liquid (bool) -> The new state of the _is_liquid variable, determines if the Chemical, True = Liquid, False = Solid. The Unit of amount is modified aswell True = Liters (L), False = Grams (g)
```

#### `add_atoms(self, element : Str, amount : Int)` : None
----
```
add_atoms(self, element : str, amount : int)

Adds Atoms of a certain Element to the Chemicals Structure, the element must be specified by it's Atomic Symbol and the number of Atoms to add as Integer

Parameters :
	element (str) -> The element to add to the Chemical, must be specified as the atomic symbol 
	amount (int) -> The number of Atoms to add of the specified element, must be positive and an integer

Valid Elements :
	Oxygen = 'O'
	Carbon = 'C'
	Nitrogen = 'N'
	Hydrogen = 'H'
```

#### `remove_atoms(self, element : Str, amount : Int)` : None
----
```
remove_atoms(self, element : str, amount : int)

Removes Atoms of a certain element from the Chemical Structure

Parameters :
	element (str) -> The element to add to the Chemical, must be specified as the atomic symbol 
	amount (str) -> The number of Atoms to add of the specified element, must be positive, an integer and less than the current number

Valid Elements :
	Oxygen = 'O'
	Carbon = 'C'
	Nitrogen = 'N'
	Hydrogen = 'H'
```

## UML Diagram
----
```mermaid
classDiagram
	class Chemical {
		Str _name
		Float _price
		Float _amount
		Dictionary[Str, Int] _atoms
		Bool _is_liquid
		Float _molcular_weight
		Int _atom_number
		Str _unit
		
		get_name(self) Str
		get_price(self) Float
		get_is_liquid(self) Bool
		get_atoms(self) Dict[Str, Int]
		get_molecular_weight(self) Float
		get_atom_number(self) Int
		get_unit(self) Str
		get_amount(self) Float
		get_unit_price(self) Float
		set_name(self, new_name : Str)
		set_price(self, new_price : Float) 
		set_amount(self, new_amount : Float)
		set_is_liquid(self, is_liquid : Bool)
		add_atom(self, atom : Str)
		remove_atom(self, index : Int)
}
```

# Acknowledgements

I have used a few prompts with ChatGPT to help out with `import` related syntax and how to to fix it.
