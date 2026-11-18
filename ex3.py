component_A = [10, 15, 20, 25, 30]
component_B = [12, 14, 22, 24, 35]
difference = []

for i in range(len(component_A)):
    difference.append(abs(component_A[i] - component_B[i]))

print(difference);

temperature = [22, 24, 23, 45, 25, 26, 48, 24]
abnormal = []

for i in range(len(temperature)):
    if temperature[i]>40:
        abnormal.append(temperature[i])
print(abnormal)
print(temperature)
    
