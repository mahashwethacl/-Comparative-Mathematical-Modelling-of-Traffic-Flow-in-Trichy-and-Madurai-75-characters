# Trichy vs Madurai: Mathematical Traffic Analysis

## 1. Study Overview

This study compares simulated seven-day traffic patterns for Tiruchirappalli and Madurai using the Greenshields model.

**Data limitation:** All observations in this analysis are simulated and are not actual traffic measurements.

## 2. City-wise Statistical Results

         Average_Density  Average_Speed  Average_Flow  Maximum_Density  Minimum_Speed
city                                                                                 
Madurai            40.80          39.60       1496.93            66.21          26.90
Trichy             36.54          41.73       1437.37            59.13          30.44


## 3. Time-period Analysis

                      Average_Density  Average_Speed  Average_Flow
city    period                                                    
Madurai Evening Peak            61.14          29.43       1789.63
        Midday                  31.26          44.37       1384.39
        Morning Peak            48.62          35.69       1730.76
        Night                   22.16          48.92       1082.95
Trichy  Evening Peak            53.00          33.50       1765.81
        Midday                  29.39          45.31       1328.53
        Morning Peak            44.01          38.00       1666.17
        Night                   19.76          50.12        988.98


## 4. Density Classification

density_category  Low  Moderate
city                           
Madurai            17        11
Trichy             22         6


## 5. Highest-density Period

- Madurai: Evening Peak (average density: 61.14 vehicles/km/lane)
- Trichy: Evening Peak (average density: 53.00 vehicles/km/lane)


## 6. Mathematical Interpretation

The Greenshields model assumes a linear relationship between speed and density. As density increases, speed decreases. Traffic flow initially increases and then decreases after critical density is crossed.

The density ratio is calculated as k/kj, where k is vehicle density and kj is assumed jam density. The Low, Moderate and High categories are illustrative thresholds, not official congestion standards.


## 7. Limitations

- The dataset is simulated, not field-observed.
- Free-flow speed and jam density are assumed.
- The study uses four representative periods per day.
- Real-world validation is required before drawing conclusions about actual city traffic.
