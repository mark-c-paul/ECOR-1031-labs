with open("engineering.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
    file.close()


defects = {"Resistor": 3, "Capacitor": 0, "Sensor": 5, "Diode": 2}

print("Components requiring attention:")

for key, value in defects.items():
    if value > 2:
        print(f"{key}: {value}")

print(f"Total defective units: {sum(defects.values())}")
