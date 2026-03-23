# Process Scheduling Simulator

A graphical Python application built with `tkinter` to simulate various non-preemptive CPU process scheduling algorithms.

## Features
- **First-Come, First-Served (FCFS)**
- **Shortest Job First (SJF)**
- **Priority Scheduling**
- **Dynamic Gantt Chart Visualization**: visually represents how processes are executed over time.
- **Detailed Metrics**: computes individual process waiting, turnaround, and completion times in addition to system averages.

## Prerequisites
- **Python 3.x**
- No external dependencies needed (uses Python's standard `tkinter` library for the GUI).

## How to use

1. Run the simulator script from your terminal:
   ```bash
   python simu.py
   ```
2. Enter the number of processes you want to simulate and click **Generate Table**.
3. Fill out the **Arrival Time**, **Burst Time**, and **Priority** for each process.
4. Click **Run FCFS**, **Run SJF**, or **Run Priority** to execute the corresponding scheduling algorithm.
5. The Gantt chart will update dynamically, and scheduling metrics will be calculated at the bottom.
6. Use the **Clear** button to reset the table and chart.
