# Dynamic CSTR Mass-Balance Simulation in Python

**Status:** First educational simulation  
**Language:** Python  
**Libraries:** NumPy and Matplotlib  
**Application:** Dynamic material balance for a continuous stirred-tank reactor (CSTR)

## Objective

Simulate how the concentration of a single reactant changes with time in a perfectly mixed, constant-volume CSTR carrying out a first-order irreversible reaction.

This is an illustrative learning model, not a validated plant model, equipment design or operating recommendation.

## Model workflow

```mermaid
flowchart TD
    A[Define reactor and feed parameters] --> B[Set initial concentration and time step]
    B --> C[Evaluate dynamic CSTR material balance]
    C --> D[Integrate using forward Euler method]
    D --> E[Generate concentration versus time profile]
    E --> F[Calculate analytical steady-state concentration]
    F --> G[Compare numerical and analytical results]
    G --> H[Interpret residence time and reaction effects]
```

## Governing equation

For species A:

dC_A/dt = (Q/V) * (C_A,in - C_A) - k * C_A

Where C_A is reactor concentration (mol/L), C_A,in is feed concentration (mol/L), Q is volumetric flow (L/min), V is reactor volume (L), and k is the first-order rate constant (1/min).

Residence time is tau = V/Q for nonzero flow. The analytical steady-state concentration is:

C_A,ss = ((Q/V) * C_A,in) / ((Q/V) + k)

For this simple model, conversion is estimated as (C_A,in - C_A)/C_A,in, assuming the outlet concentration equals the perfectly mixed reactor concentration and feed concentration is nonzero.

## Illustrative inputs

| Parameter | Value | Unit |
|---|---:|---|
| Reactor volume | 1,000 | L |
| Inlet/outlet flow | 100 | L/min |
| Feed concentration | 2.0 | mol/L |
| First-order rate constant | 0.05 | 1/min |
| Initial reactor concentration | 0.0 | mol/L |
| Simulation duration | 120 | min |
| Time step | 0.1 | min |

These values are selected for teaching and are not measured industrial data.

## Run the simulation

1. Open [Google Colab](https://colab.research.google.com/).
2. Create a new notebook.
3. Copy the contents of cstr_mass_balance_simulation.py into a code cell, or upload the file.
4. Run the cell. If needed, install dependencies with: !pip install numpy matplotlib

## Numerical method

The code uses explicit forward Euler integration:

C_A(next) = C_A(current) + dt * [(Q/V)(C_A,in - C_A(current)) - k*C_A(current)]

The final simulated concentration is checked against the analytical steady-state value. A conservative stability condition for this linear model is dt < 2 / (Q/V + k).

## Assumptions and limitations

- Perfect mixing; reactor concentration equals outlet concentration.
- Constant volume, volumetric flow and model parameters.
- Isothermal operation; no energy balance.
- One reactant and one first-order reaction; no side reactions or mass-transfer limitations.
- No parameter fitting, uncertainty analysis or validation against experimental or plant data.
- Forward Euler integration introduces numerical error.

## Next development steps

1. Add parameter sensitivity for flow rate and reaction rate constant.
2. Compare Euler integration with an analytical transient solution or higher-order solver.
3. Add plots for reaction rate and conversion.
4. Add a separate energy balance only after the material-balance model is understood.
5. Explore data-driven prediction after generating and validating suitable datasets.

## Engineering interpretation

A CSTR concentration approaches a steady state because continuous feed and outlet flow interact with reaction consumption. Increasing flow relative to volume generally reduces residence time; increasing the first-order rate constant increases reactant consumption. Change one parameter at a time and check units and assumptions.
