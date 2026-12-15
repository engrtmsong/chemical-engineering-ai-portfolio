"""
Lesson 02 — Python data types and operators for Chemical Engineers
Run in Google Colab or Python 3. Illustrative learning examples only.
"""
temperature_c = 95.0
pressure_bar = 2.5
reactor_id = 101
chemical_name = "Methanol"
is_operating = True

print("DATA TYPES")
for name, value in {
    "temperature_c": temperature_c,
    "pressure_bar": pressure_bar,
    "reactor_id": reactor_id,
    "chemical_name": chemical_name,
    "is_operating": is_operating,
}.items():
    print(name, type(value).__name__)

mass_kg = 750.0
volume_m3 = 3.0
density_kg_m3 = mass_kg / volume_m3
temperature_k = temperature_c + 273.15

print("\nENGINEERING CALCULATIONS")
print(f"Density: {density_kg_m3:.2f} kg/m^3")
print(f"Temperature: {temperature_k:.2f} K")

within_temperature_range = 60.0 <= temperature_c <= 110.0
print("Within illustrative temperature range:", within_temperature_range)

assert density_kg_m3 == 250.0
assert abs(temperature_k - 368.15) < 1e-9
assert within_temperature_range
print("All Lesson 02 checks passed.")
