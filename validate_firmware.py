import csv

tests = [
    ("TC01", 42, 60, "NORMAL"),
    ("TC02", 87, 48, "ALERT"),
    ("TC03", 50, 50, "NORMAL")
]

with open("validation/validation_results.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Test ID", "Value", "Threshold",
        "Expected", "Observed", "Result"
    ])

    for test_id, value, threshold, expected in tests:
        observed = "ALERT" if value > threshold else "NORMAL"
        result = "PASS" if observed == expected else "FAIL"

        writer.writerow([
            test_id, value, threshold,
            expected, observed, result
        ])

        print(test_id, result)

print("Validation completed!")