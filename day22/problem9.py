'''
Priority Mapping:
Create class Patient.
Sort:
Count symptom frequencies.
Most common symptom:
Emergency patients:
'''
class Patient:
    def __init__(self, patient_id, patient_name,
                 severity, symptoms):
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.severity = severity
        self.symptoms = symptoms


priority = {
    "Critical": 1,
    "Serious": 2,
    "Normal": 3
}

n = int(input())

patients = []

symptom_freq = {}

for _ in range(n):
    pid = input()
    pname = input()
    severity = input()

    symptoms = input().split(",")

    patient = Patient(
        pid,
        pname,
        severity,
        symptoms
    )

    patients.append(patient)

    for s in symptoms:
        symptom_freq[s] = symptom_freq.get(s, 0) + 1

patients.sort(
    key=lambda p: priority[p.severity]
)

print("Patient Queue:")

for p in patients:
    print(p.patient_name, p.severity)

common_symptom = max(
    symptom_freq,
    key=symptom_freq.get
)

print("Most Common Symptom:", common_symptom)

print("Emergency Patients:")

for p in patients:
    if p.severity == "Critical":
        print(p.patient_name)