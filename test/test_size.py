import os, sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from sampleclass.Chemical import Chemical

# Define the Analytically calculated sizes
water_size = 140
styrene_size = 142
alanine_size = 184

# Define the Class Instances
water = Chemical("Water", 10.00, 1, { 'H': 2, 'O' : 1}, True)
styrene = Chemical("Styrene", 50.00 , 100, { 'C': 8, 'H' : 8}, False)
alanine = Chemical("Alanine", 299.99 , 500, { 'C' : 3, 'H' : 6, 'O' : 2, 'N' : 1 }, False)

# Print the sizes
print(f"Water : Analytical - {water_size}, Empirical - {sys.getsizeof(water)}")
print(f"Styrene : Analytical - {styrene_size}, Empirical - {sys.getsizeof(styrene)}")
print(f"Alanine : Analytical - {alanine_size}, Empirical - {sys.getsizeof(alanine)}")
