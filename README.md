# Wi-Fi Scheduler Simulation: CSMA vs TDMA

Discrete-event simulation comparing two Wi-Fi MAC scheduling protocols
for dense network deployments, relevant to industrial automation and
smart factory environments.

## What this project does
- Simulates 10 Wi-Fi nodes competing for channel access
- Compares CSMA (random backoff) vs TDMA (guaranteed slots)
- Measures and plots packet delay distributions
- Shows TDMA is 2.24x more predictable than CSMA

## Technologies used
- Python 3.13
- SimPy (discrete-event simulation)
- NumPy (numerical analysis)
- Matplotlib (results visualisation)

## Results
![Scheduler Results](scheduler_results.png)

## How to run
pip install simpy numpy matplotlib
python wifi_scheduler.py
