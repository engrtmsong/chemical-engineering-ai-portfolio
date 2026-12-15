"""
EXERCISE 01: MASS PROCESSED AND PRODUCT RECOVERY

Problem
-------
A process receives a feed stream at 750 kg/h for 12 hours.
Assume the product recovery is 80% of the total feed processed.

Tasks
-----
1. Calculate the total feed processed in kg.
2. Calculate the product mass recovered in kg.
3. Run the program and compare your results with the expected values.

Assumptions
-----------
- Feed flow rate remains constant throughout the operating period.
- Recovery remains constant at 80%.
- The calculation is a simplified educational example.
"""

# Enter the given values.
feed_flow_rate_kg_h = 750
operating_time_h = 12
recovery_percent = 80

# TODO 1: Calculate total feed processed.
# Hint: mass = mass flow rate * operating time
total_feed_kg = feed_flow_rate_kg_h * operating_time_h

# TODO 2: Calculate product recovered.
# Hint: product mass = total feed * recovery percentage / 100
product_mass_kg = total_feed_kg * recovery_percent / 100

print("Total feed processed:", total_feed_kg, "kg")
print("Product recovered:", product_mass_kg, "kg")

# Expected results for checking your work:
# Total feed processed: 9000 kg
# Product recovered: 7200 kg

# Reflection:
# 1. What happens to product mass if recovery decreases to 70%?
# 2. What happens if operating time increases to 16 hours?
# 3. What assumptions would need checking before using this calculation
#    for an actual industrial process?
