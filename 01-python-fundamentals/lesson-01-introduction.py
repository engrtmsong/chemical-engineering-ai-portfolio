"""
LESSON 01: INTRODUCTION TO PYTHON FOR CHEMICAL ENGINEERS

Purpose
-------
Learn the first Python building blocks and use them in a simple
mass-processing calculation.

How to run
----------
Run this file with Python, or copy the sections into Google Colab.
"""

# 1. Your first Python instructions
# print() displays information on the screen.
print("Hello, Chemical Engineering!")
print("I am learning Python for process engineering and AI.")

# 2. Variables
# A variable stores a value that we can use later.
temperature_c = 150       # degrees Celsius
pressure_bar = 5          # bar
flow_rate_kg_h = 250      # kilograms per hour

print("\nOperating information:")
print("Temperature:", temperature_c, "°C")
print("Pressure:", pressure_bar, "bar")
print("Flow rate:", flow_rate_kg_h, "kg/h")

# 3. Common data types
process_name = "Illustrative production process"  # str: text
operating_hours = 8                               # int: whole number
recovery_fraction = 0.80                          # float: decimal number
is_running = True                                 # bool: True or False

print("\nData types:")
print(type(process_name))
print(type(operating_hours))
print(type(recovery_fraction))
print(type(is_running))

# 4. Basic arithmetic
# Suppose a process handles 500 kg of feed per hour for 8 hours.
mass_flow_rate_kg_h = 500
operating_time_h = 8

total_mass_kg = mass_flow_rate_kg_h * operating_time_h

print("\nMass processed:")
print("Total mass processed:", total_mass_kg, "kg")

# 5. Product recovery
# If 80% of the feed is recovered as the product:
recovery_percent = 80
product_mass_kg = total_mass_kg * recovery_percent / 100

print("Product recovered:", product_mass_kg, "kg")

# 6. A useful habit: include units in variable names or comments.
# This simple example assumes constant flow and recovery over the
# operating period. Real processes may require time-varying data,
# losses, recycle streams, and a more complete material balance.

# 7. Try changing these values:
# - mass_flow_rate_kg_h
# - operating_time_h
# - recovery_percent
# Then run the calculations again and observe the results.
