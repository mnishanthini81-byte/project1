class Patient:
    def __init__(self, patient_id, name, age, gender, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.disease = disease

    def display(self):
        print("-" * 50)
        print("Patient ID :", self.patient_id)
        print("Name       :", self.name)
        print("Age        :", self.age)
        print("Gender     :", self.gender)
        print("Disease    :", self.disease)


patients = []


def add_patient():
    patient_id = input("Enter Patient ID: ")
    name = input("Enter Patient Name: ")
    age = input("Enter Age: ")
    gender = input("Enter Gender: ")
    disease = input("Enter Disease: ")

    patient = Patient(patient_id, name, age, gender, disease)
    patients.append(patient)

    print("\nPatient added successfully!\n")


def view_patients():
    if len(patients) == 0:
        print("\nNo patient records found.\n")
    else:
        print("\nPatient Records")
        for patient in patients:
            patient.display()


def search_patient():
    pid = input("Enter Patient ID to Search: ")

    for patient in patients:
        if patient.patient_id == pid:

def delete_patient():
    pid = input("Enter Patient ID to Delete: ")

    for patient in patients:
        if patient.patient_id == pid:
            patients.remove(patient)
            print("\nPatient record deleted successfully.\n")
            return

    print("\nPatient not found.\n")


while True:
    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")
    print("1. Add Patient")
    print("2. View All Patients")
    print("3. Search Patient")
    print("4. Delete Patient")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_patient()
    elif choice == "2":
        view_patients()
    elif choice == "3":
        search_patient()
    elif choice == "4":
        delete_patient()
    elif choice == "5":
        print("Thank you for using Hospital Management System!")
        break
    else:
        print("Invalid choice! Please try again.")
