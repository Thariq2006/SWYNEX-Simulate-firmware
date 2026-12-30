import csv
import os

INPUT_FILE = "input/practice-data.csv"
OUTPUT_FILE = "output/simulated_output.csv"


def simulate_firmware():
    os.makedirs("output", exist_ok=True)

    with open(INPUT_FILE, "r") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    with open(OUTPUT_FILE, "w", newline="") as file:
        fieldnames = list(records[0].keys()) + ["firmware_state"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for record in records:
            value = float(record["value"])
            threshold = float(record["threshold"])

            if value > threshold:
                state = "ALERT"
            else:
                state = "NORMAL"

            record["firmware_state"] = state
            writer.writerow(record)

    print("Firmware Simulation Completed!")
    print("Total sensor readings:", len(records))
    print("Output saved:", OUTPUT_FILE)


simulate_firmware()