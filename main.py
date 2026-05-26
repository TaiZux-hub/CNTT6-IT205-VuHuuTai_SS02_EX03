print("--- PATIENT TRIAGE SYSTEM ---")

patient_name = input("Enter patient name: ")
patient_age = int(input("Enter patient age: "))

if patient_name == "" or patient_age == " " or patient_age < 0 or patient_age > 150:

    print("\nERROR:")
    print("Invalid patient name or invalid age (0-150)!")

    
else:

    if patient_age < 6:
        result = "PRIORITY: Pediatric patient - Transfer to Pediatrics Department."

    elif patient_age >= 80:
        result = "PRIORITY: Elderly patient - Wheelchair support and transfer to Geriatrics."

    else:
        result = "NORMAL CHECKUP: Please take a queue number and wait in the lobby."

 
    print("\n=== ELECTRONIC MEDICAL TICKET ===")

    print("Patient Name:", patient_name)
    print("Patient Age:", patient_age)
    print("Triage Result:", result)

    print("\nProcess completed.")