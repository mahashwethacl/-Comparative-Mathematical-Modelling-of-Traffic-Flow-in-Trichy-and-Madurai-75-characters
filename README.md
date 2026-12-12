# Comparative Mathematical Modelling of Traffic Flow in Trichy and Madurai

## Project Overview

This project develops a mathematical framework to analyse and compare urban traffic flow patterns in Tiruchirappalli (Trichy) and Madurai.

The study combines Greenshields' traffic flow model, the Lighthill-Whitham-Richards (LWR) model, differential equations, numerical methods and Python-based simulations.

A seven-day simulated traffic dataset is used to investigate vehicle density, speed, traffic flow and congestion behaviour across different periods of the day.

## Objectives

- Develop mathematical models for urban traffic flow.
- Study the relationship between traffic density, speed and flow.
- Simulate traffic density propagation using the LWR equation.
- Compare seven-day traffic scenarios for Trichy and Madurai.
- Perform parameter sensitivity analysis.
- Visualize mathematical results using Python.

## Mathematical Models

### 1. Greenshields Traffic Flow Model

Speed-density relationship:

v = vf(1 - k/kj)

Traffic flow:

q = kv

Maximum traffic flow:

qmax = vf × kj / 4

Critical density:

kc = kj / 2

Where:

- v = Traffic speed
- vf = Free-flow speed
- k = Vehicle density
- kj = Jam density
- q = Traffic flow

### 2. Lighthill-Whitham-Richards (LWR) Model

Traffic conservation equation:

∂k/∂t + ∂q/∂x = 0

Using Greenshields' relationship:

∂k/∂t + vf(1 - 2k/kj)∂k/∂x = 0

The equation is solved numerically using the Lax-Friedrichs finite difference method.

## Simulation Parameters

| Parameter | Value |
|---|---:|
| Free-flow speed | 60 km/hour |
| Jam density | 120 vehicles/km/lane |
| Road length | 5 km |
| Simulation duration | 30 minutes |
| Study duration | 7 days |
| Time periods | 4 per day |

These are illustrative model assumptions, not measured city parameters.

## Dataset

The project generates 56 simulated observations:

- 28 observations for Trichy.
- 28 observations for Madurai.
- Four periods per day.
- Seven consecutive days.

All generated observations are explicitly labelled as simulated.

## Methodology

1. Define the mathematical traffic flow models.
2. Generate seven-day simulated traffic data.
3. Calculate density, speed and flow.
4. Perform comparative statistical analysis.
5. Solve the LWR equation numerically.
6. Conduct sensitivity analysis.
7. Generate graphical outputs and research interpretation.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Differential Equations
- Numerical Methods
- Mathematical Modelling

## Project Structure

```text
.
├── data/
├── src/
│   ├── greenshields.py
│   ├── lwr_model.py
│   ├── traffic_simulation.py
│   ├── comparison.py
│   ├── sensitivity_analysis.py
│   └── results_report.py
├── outputs/
├── documentation/
├── README.md
└── requirements.txt
```

## Execution

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the programs:

```bash
python src/greenshields.py
python src/lwr_model.py
python src/traffic_simulation.py
python src/comparison.py
python src/sensitivity_analysis.py
python src/results_report.py
```

## Research Limitations

- The seven-day dataset is simulated and not based on actual traffic observations.
- Model parameters are assumed for demonstration.
- Real-world validation using comparable traffic measurements is required.
- The results should not be interpreted as an actual ranking of traffic congestion in the two cities.

## Expected Outcomes

- Mathematical representation of traffic flow.
- Numerical simulation of traffic density propagation.
- Comparative traffic statistics.
- Sensitivity analysis of model parameters.
- Graphical interpretation of simulated urban traffic patterns.

## Author

Mathematical Modelling Project  
B.Sc. Mathematics

## License

MIT License
