"""
Task 9: Disease Diagnosis Program
File: task9_disease_diagnosis.py
"""


def diagnose(symptom1, symptom2):
    """Matches symptom pairs to target medical diagnoses."""
    # Convert inputs to lowercase sets for flexible matching order
    symptoms = {symptom1.strip().lower(), symptom2.strip().lower()}

    if symptoms == {"fever", "headache"}:
        return "Malaria"
    elif symptoms == {"fever", "abdominal pain"}:
        return "Typhoid"
    elif symptoms == {"cough", "shortness of breath"}:
        return "Pneumonia"
    elif symptoms == {"frequent urination", "excessive thirst"}:
        return "Diabetes"
    else:
        return None


def main():
    # a. Display welcome message
    print("==========================================")
    print("       WELCOME TO JESHI HOSPITAL          ")
    print("==========================================")

    # b. Capture patient details
    name = input("Enter Patient Name: ")
    gender = input("Enter Gender: ")
    age = input("Enter Age: ")
    residence = input("Enter Place of Residence: ")

    # c. Capture two symptoms
    print("\n--- Patient Symptom Input ---")
    s1 = input("Enter Symptom 1: ")
    s2 = input("Enter Symptom 2: ")

    # d & e. Determine diagnosis
    result = diagnose(s1, s2)

    # f. Display formatted diagnostic output
    print("\n" + "=" * 45)
    print("           PATIENT DIAGNOSIS REPORT        ")
    print("=" * 45)
    print(f"Patient Name: {name} ({gender}, {age} yrs)")
    print(f"Residence:    {residence}")
    print(f"Symptoms:     {s1}, {s2}")
    print("-" * 45)

    if result:
        print(f"DIAGNOSIS:    {result}")
    else:
        print("DIAGNOSIS:    Unrecognized symptom combination.")
        print("NOTICE:       Please refer the patient for clinical tests.")
    print("=" * 45)


if __name__ == "__main__":
    main()