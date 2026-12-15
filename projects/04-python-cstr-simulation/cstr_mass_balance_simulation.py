"""
Dynamic CSTR mass-balance simulation — first-order reaction.
Illustrative educational model only; not a plant design or operating model.

Species A balance:
dC_A/dt = (Q/V) * (C_A,in - C_A) - k * C_A
Assumptions: perfectly mixed, constant-volume, constant flow,
constant feed concentration and first-order reaction; isothermal.
Forward Euler integration is used.
"""
import numpy as np
import matplotlib.pyplot as plt

# Illustrative inputs
volume_l = 1000.0
flow_l_min = 100.0
feed_concentration_mol_l = 2.0
rate_constant_per_min = 0.05
initial_concentration_mol_l = 0.0
simulation_time_min = 120.0
time_step_min = 0.1

if volume_l <= 0 or flow_l_min < 0 or rate_constant_per_min < 0:
    raise ValueError("Check volume, flow and rate constant.")
if time_step_min <= 0 or simulation_time_min <= 0:
    raise ValueError("Time step and simulation duration must be positive.")

time_min = np.arange(0.0, simulation_time_min + time_step_min, time_step_min)
concentration_mol_l = np.zeros_like(time_min)
concentration_mol_l[0] = initial_concentration_mol_l
dilution_rate_per_min = flow_l_min / volume_l

for i in range(1, len(time_min)):
    previous = concentration_mol_l[i - 1]
    accumulation = dilution_rate_per_min * (feed_concentration_mol_l - previous)
    reaction = rate_constant_per_min * previous
    concentration_mol_l[i] = previous + (accumulation - reaction) * time_step_min
    if concentration_mol_l[i] < 0:
        raise RuntimeError("Numerical concentration became negative.")

steady_state = (
    dilution_rate_per_min * feed_concentration_mol_l
    / (dilution_rate_per_min + rate_constant_per_min)
)
final_concentration = concentration_mol_l[-1]
final_conversion = (1.0 - final_concentration / feed_concentration_mol_l) * 100.0
steady_state_conversion = (1.0 - steady_state / feed_concentration_mol_l) * 100.0

print("DYNAMIC CSTR SIMULATION")
print("-----------------------")
print(f"Residence time: {volume_l / flow_l_min:.2f} min")
print(f"Concentration at {simulation_time_min:.1f} min: {final_concentration:.4f} mol/L")
print(f"Conversion at final time: {final_conversion:.2f}%")
print(f"Analytical steady-state concentration: {steady_state:.4f} mol/L")
print(f"Analytical steady-state conversion: {steady_state_conversion:.2f}%")

plt.figure(figsize=(9, 5))
plt.plot(time_min, concentration_mol_l, label="Simulated reactor concentration")
plt.axhline(steady_state, linestyle="--", label="Analytical steady state")
plt.xlabel("Time (min)")
plt.ylabel("Concentration of A (mol/L)")
plt.title("Dynamic CSTR Response — First-Order Reaction")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

assert np.all(concentration_mol_l >= 0.0)
assert final_concentration <= feed_concentration_mol_l
assert abs(final_concentration - steady_state) < 0.01
print("Simulation checks passed.")
