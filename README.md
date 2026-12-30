# SWYNEX Internship – Task 02
## Simulate Firmware

### Project Overview
This project simulates firmware for a sensor monitoring system using Python. It reads sensor values from a CSV file and compares them with their threshold values.

### Sensors Used
- Voltage
- Current
- Temperature

### Working Principle
1. Read sensor data from the input CSV file.
2. Compare each sensor reading with its threshold.
3. If the reading is greater than the threshold, the firmware state becomes ALERT.
4. Otherwise, the state becomes NORMAL.
5. Save the simulated results into an output CSV file.

### Validation
Three test cases were considered:
- Normal sensor reading.
- Threshold exceeded.
- Reading equal to threshold.

### Assumptions
- The supplied practice data is used as simulation input.
- A reading greater than the threshold generates ALERT.
- A reading equal to or below the threshold generates NORMAL.
- The original status field is preserved.

### Limitations
- This is a software-based simulation.
- No physical sensors or microcontroller are connected.
- The output does not represent real-time hardware readings.

### How to Run
Run the following command in VS Code terminal:

`py src/simulator.py`

### Output
The simulator generates `output/simulated_output.csv`.