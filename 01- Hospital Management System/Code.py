def main_menu():
print("HOSPITAL MANAGEMENT SYSTEM")

while True:  
    print("1. Patient Management")  
    print("2. Doctor Management")  
    print("3. Appointment Management")  
    print("4. Billing Management")  
    print("5. Medicine Inventory")  
    print("6. Hospital Reports")  
    print("7. Exit")  

    choice=int(input("Enter your choice:"))  

    if choice==1:  
        patient_menu()  

    elif choice==2:  
        doctor_menu()

    elif choice==3:  
        appointment_menu()

    elif choice==4:  
        billing_menu()

    elif choice==5:  
        medicine_menu()

    elif choice==6:  
        hospital_reports_menu()

    elif choice==7:  
        print("Thank You for visiting")  
        break  

    else:  
        print("Invalid Choice")

main_menu()

patients=[]
def add_patient():
    d={}
    d["Id"]= int(input("Enter patient Id:"))
    for p in patients:
        if p["Id"]==d["Id"]:
            print("Patient ID already exists!")
            return
    d["Name"]=input("Enter patient name:")
    d["Age"]=int(input("Enter patient age:"))
    d["Gender"]=input("Enter patient Gender:")
    d["Contact"]=int(input("Enter patient phone number:"))
    d["Disease"]=input("Enter patient disease:")
    patients.append(d)

def view_patient():
    if not patients:
        print("No patient found")
        return
    for t in patients:
        print(t)

def search_patient():
    id=int(input("Enter id:"))
    for t in patients:
        if t["Id"]==id:
            print("Patient found")
            print(t)
            return
    print("Patient not found")

def update_patient():
    id=int(input("Enter patient Id:"))

    for t in patients:
        if t["Id"]==id:

            print("\nWhat do you want to update?")
            print("1. Name")
            print("2. Age")
            print("3. Gender")
            print("4. Contact")
            print("5. Disease")

            chc=int(input("Enter choice:"))

            if chc==1:
                t["Name"]=input("Enter name:")
            elif chc==2:
                t["Age"]=int(input("Enter age:"))
            elif chc==3:
                t["Gender"]=input("Enter gender:")
            elif chc==4:
                t["Contact"]=input("Enter phone number:")
            elif chc==5:
                t["Disease"]=input("Enter disease:")
            else:
                print("Invalid entry")
                return

            print("Patient updated successfully")
            return

    print("Patient not found")

def delete_patient():
    id=int(input("Enter patient Id:"))

    for t in patients:
        if t["Id"]==id:
            patients.remove(t)
            print("Patient deleted successfully")
            return

    print("Patient not found")
    
def patient_menu():
    while True:
        print("PATIENT MANAGEMENT\n")
        print("1. Add Patient\n")
        print("2. View all Patients\n")
        print("3. Search Patient\n")
        print("4. Update Patient\n")
        print("5. Delete Patient\n")
        print("6. Back to Main Menu\n")
        ch=int(input(" Enter your choice:"))
        if ch==1:
            add_patient()
        elif ch==2:
            view_patient()
        elif ch==3:
            search_patient()
        elif ch==4:
            update_patient()
        elif ch==5:
            delete_patient()
        elif ch==6:
            print("Back to Menu")
            break
        else:
            print("Invalid Choice")


doctors=[]
def add_doctor():
    d1={}
    d1["Id"]=int(input("Enter doctor Id:"))
    
    for d in doctors:
        if d["Id"]==d1["Id"]:
            print("Doctor ID already exists")
            return
            
    d1["Name"]=input("Enter doctor name:")
    d1["Age"]=int(input("Enter doctor age:"))
    d1["Gender"]=input("Enter doctor Gender:")
    d1["Contact"]=input("Enter doctor phone number:")
    d1["Department"]=input("Enter doctor department:")

    doctors.append(d1)

def view_doctor():
    if not doctors:
        print("No doctor found")
        return
    for t in doctors:
        print(t)

def search_doctor():
    id=int(input("Enter id:"))
    for t in doctors:
        if t["Id"]==id:
            print("Doctor found")
            print(t)
            return
    print("Doctor not found")

def update_doctor():
    id=int(input("Enter doctor Id:"))

    for t in doctors:
        if t["Id"]==id:

            print("\nWhat do you want to update?")
            print("1. Name")
            print("2. Age")
            print("3. Gender")
            print("4. Contact")
            print("5. Department")

            chc=int(input("Enter choice:"))

            if chc==1:
                t["Name"]=input("Enter name:")
            elif chc==2:
                t["Age"]=int(input("Enter age:"))
            elif chc==3:
                t["Gender"]=input("Enter gender:")
            elif chc==4:
                t["Contact"]=input("Enter phone number:")
            elif chc==5:
                t["Department"]=input("Enter department:")
            else:
                print("Invalid entry")
                return

            print("Doctor updated successfully")
            return

    print("Doctor not found.")

def delete_doctor():
    id=int(input("Enter doctor Id:"))

    for t in doctors:
        if t["Id"]==id:
            doctors.remove(t)
            print("Doctor deleted successfully!")
            return

    print("Doctor not found")

def doctor_menu():
    while True:
        if choice==1:
            add_doctor()
        elif choice==2:
            view_doctor()
        elif choice==3:
            search_doctor()
        elif choice==4:
            update_doctor()
        elif choice==5:
            delete_doctor()
        elif choice==6:
            break
        else:
            print("Invalid choice")
            

appointments=[]


def add_appointment():
    app = int(input("Enter appointment ID:"))
    
    for t in appointments:
        if t["Appointment ID"]==app:
            print("Appointment ID already exists")
            return

    patient_id=int(input("Enter patient ID:"))

    patient_found=False
    for p in patients:
        if p["Id"]==patient_id:
            patient_found=True
            break

    if not patient_found:
        print("Patient not found")
        return

    doctor_id=int(input("Enter doctor ID:"))

    doctor_found=False
    for d in doctors:
        if d["Id"]==doctor_id:
            doctor_found=True
            break

    if not doctor_found:
        print("Doctor not found")
        return

    date=input("Enter date (DD-MM-YYYY):")
    time=input("Enter time:")
    
    for t in appointments:
        if (t["Patient ID"]==patient_id and
            t["Doctor ID"]==doctor_id and
            t["Date"]==date and
            t["Time"]==time):
            print("This appointment already exists")
            return

    appointment={}
    appointment["Appointment ID"]=app
    appointment["Patient ID"]=patient_id
    appointment["Doctor ID"]=doctor_id
    appointment["Date"]=date
    appointment["Time"]=time

    appointments.append(appointment)
    print("Appointment stored successfully")
    
def view_appointment():
    if not appointments:
        print("No appointment found")
        return

    for t in appointments:
        print(t)

def search_appointment():
    app=int(input("Enter appointment ID:"))

    for t in appointments:
        if t["Appointment ID"]==app:
            print("Appointment found")
            print(t)
            return
    print("Appointment not found")

def update_appointment():
    app=int(input("Enter appointment ID:"))

    for t in appointments:
        if t["Appointment ID"]==app:

            print("1. Time")
            print("2. Date")

            ch=int(input("Enter choice:"))

            if ch==1:
                t["Time"]=input("Enter time:")

            elif ch==2:
                t["Date"]=input("Enter date:")

            else:
                print("Invalid choice")
                return

            print("Appointment updated successfully")
            return

    print("Appointment not found")

def delete_appointment():
    app=int(input("Enter appointment Id:"))

    for t in appointments:
        if t[" Appointment Id"]==app:
            appointments.remove(t)
            print("Appointment deleted successfully!")
            return
    print("Appointment not found")
        
def appointment_menu():
    while True:
        print("\nAPPOINTMENT MANAGEMENT\n")
        print("1. Add Appointment")
        print("2. View All Appointments")
        print("3. Search Appointment")
        print("4. Update Appointment")
        print("5. Delete Appointment")
        print("6. Back to Main Menu")

        ch=int(input("Enter your choice:"))

        if ch==1:
            add_appointment()
        elif ch==2:
            view_apppointment()
        elif ch==3:
            search_appointmemt()
        elif ch==4:
            update_appointment()
        elif ch==5:
            delete_appointment()
        elif ch==6:
            break
        else:
            print("Invalid choice")

bills=[]

def add_bill():
    bill_id=int(input("Enter Bill ID:"))
    exists=False

    for b in bills:
        if b["Bill ID"]==bill_id:
            exists=True
            break
    if exists:
        print("Bill already exists")
        return
          
    patient_id=int(input("Enter Patient ID: "))
    exist=False

    for p in patients:
        if p["Id"]==patient_id:
            exist=True
            break

    if not exist:
        print("Patient does not exist")
        return 
     
    bill_date=input("Enter bill date (DD-MM-YYYY): ")

    consultation_fee=float(input("Enter consultation fee:"))
    medicine_fee=float(input("Enter medicine fee:"))
    other_fee=float(input("Enter other charges:"))
    
    total_fee=consultation_fee+medicine_fee+other_fee

    status=input("Enter payment status (Paid/Pending):")

    bill={
        "Bill ID": bill_id,
        "Patient ID": patient_id,
        "Bill Date": bill_date,
        "Consultation Fee": consultation_fee,
        "Medicine Fee": medicine_fee,
        "Other Charges": other_fee,
        "Total Fee": total_fee,
        "Payment Status": status
    }
    bills.append(bill)
    print("Bill added successfully")   

  
def view_bill():
    if not bills:
        print("No bills found")
        return

    for b in bills:
        print("Bill ID:",b["Bill ID"])
        print("Patient ID:",b["Patient ID"])
        print("Bill Date:",b["Bill Date"])
        print("Consultation Fee:",b["Consultation Fee"])
        print("Medicine Fee:",b["Medicine Fee"])
        print("Other Charges:",b["Other Charges"])
        print("Total Fee:",b["Total Fee"])
        print("Payment Status:",b["Payment Status"])

def search_bill():
    b_id=int(input("Enter Bill ID:"))
    found=False
    for b in bills:
        if b_id=b["Bill ID"]:
            found=True
            print("Bill found")
            break
            
    if not found:
        print("Bill does not exist")


def update_bill():
    b_id=int(input("Enter Bill ID:"))
    found=False

    for b in bills:
        if b_id==b["Bill ID"]:
            found=True

            print("What do you want to update?")
            print("1. Bill Date")
            print("2. Consultation Fee")
            print("3. Medicine Fee")
            print("4. Other Charges")
            print("5. Payment Status")

            choice=input("Enter your choice:")

            if choice=="1":
                b["Bill Date"]=input("Enter new Bill Date:")

            elif choice=="2":
                b["Consultation Fee"]=float(input("Enter new Consultation Fee:"))

            elif choice=="3":
                b["Medicine Fee"]=float(input("Enter new Medicine Fee:"))

            elif choice=="4":
                b["Other Charges"]=float(input("Enter new Other Charges:"))

            elif choice=="5":
                b["Payment Status"]=input("Enter new Payment Status (Paid/Pending):")

            else:
                print("Invalid choice")
                return

            b["Total Fee"]=(b["Consultation Fee"]+b["Medicine Fee"]+b["Other Charges"])
            print("Bill updated successfully!")
            break

    if not found:
        print("Bill does not exist!")

def delete_bill():
    b_id=int(input("Enter Bill ID:"))
    found=False

    for b in bills:
        if b_id==b["Bill ID"]:
            found=True
            bills.remove(b)
            print("Bill deleted successfully")
            break

    if not found:
        print("Bill does not exist")

def billing_menu():
    while True:
        print("Billing Management")
        print("1. Add Bill")
        print("2. View Bills")
        print("3. Search Bill")
        print("4. Update Bill")
        print("5. Delete Bill")
        print("6. Back to Main Menu")

        choice=input("Enter your choice:")

        if choice=="1":
            add_bill()
        elif choice=="2":
            view_bill()
        elif choice=="3":
            search_bill()
        elif choice=="4":
            update_bill()
        elif choice=="5":
            delete_bill()
        elif choice=="6":
            break
        else:
            print("Invalid choice")


medicines=[]

def add_medicine():
    med_id=int(input("Enter Medicine ID:"))

    exists=False
    for m in medicines:
        if m["Medicine ID"]==med_id:
            exists=True
            break

    if exists:
        print("Medicine already exists")
        return

    name=input("Enter Medicine Name:")
    category=input("Enter Medicine Category:")
    quantity=int(input("Enter Quantity:"))
    price=float(input("Enter Price per unit:"))
    expiry=input("Enter Expiry Date (DD-MM-YYYY):")

    medicine={
        "Medicine ID":med_id,
        "Medicine Name":name,
        "Category":category,
        "Quantity":quantity,
        "Price":price,
        "Expiry Date":expiry
    }

    medicines.append(medicine)
    print("Medicine added successfully")
    

def view_medicine():
    if not medicines:
        print("No medicines found")
        return

    for m in medicines:
        print("Medicine ID:",m["Medicine ID"])
        print("Medicine Name:",m["Medicine Name"])
        print("Category:",m["Category"])
        print("Quantity:",m["Quantity"])
        print("Price:",m["Price"])
        print("Expiry Date:",m["Expiry Date"])


def search_medicine():
    med_id=int(input("Enter Medicine ID:"))
    found=False

    for m in medicines:
        if med_id==m["Medicine ID"]:
            found=True

            print("Medicine ID:",m["Medicine ID"])
            print("Medicine Name:",m["Medicine Name"])
            print("Category:",m["Category"])
            print("Quantity:",m["Quantity"])
            print("Price:",m["Price"])
            print("Expiry Date:",m["Expiry Date"])
            break

    if not found:
        print("Medicine does not exist")


def update_medicine():
    med_id=int(input("Enter Medicine ID:"))
    found=False

    for m in medicines:
        if med_id==m["Medicine ID"]:
            found=True

            print("What do you want to update")
            print("1. Medicine Name")
            print("2. Category")
            print("3. Quantity")
            print("4. Price")
            print("5. Expiry Date")

            choice=input("Enter your choice:")

            if choice=="1":
                m["Medicine Name"]=input("Enter new Medicine Name:")

            elif choice=="2":
                m["Category"]=input("Enter new Category:")

            elif choice=="3":
                m["Quantity"]=int(input("Enter new Quantity:"))

            elif choice=="4":
                m["Price"]=float(input("Enter new Price:"))

            elif choice=="5":
                m["Expiry Date"]=input("Enter new Expiry Date:")

            else:
                print("Invalid choice")
                return

            print("Medicine updated successfully")
            break

    if not found:
        print("Medicine does not exist")


def delete_medicine():
    med_id=int(input("Enter Medicine ID:"))
    found = False

    for m in medicines:
        if med_id==m["Medicine ID"]:
            found=True
            medicines.remove(m)
            print("Medicine deleted successfully")
            break

    if not found:
        print("Medicine does not exist")


def low_stock():
    found=False

    for m in medicines:
        if m["Quantity"]<=10:
            found=True
            print(m["Medicine Name"],"- Stock:",m["Quantity"])

    if not found:
        print("No medicines with low stock")
            


def medicine_menu():
    while True:
        print("Medicine Inventory Management")
        print("1. Add Medicine")
        print("2. View Medicines")
        print("3. Search Medicine")
        print("4. Update Medicine")
        print("5. Delete Medicine")
        print("6. Low Stock Alert")
        print("7. Back to Main Menu")

        choice=input("Enter your choice:")

        if choice=="1":
            add_medicine()

        elif choice=="2":
            view_medicine()

        elif choice=="3":
            search_medicine()

        elif choice=="4":
            update_medicine()

        elif choice=="5":
            delete_medicine()

        elif choice=="6":
            low_stock()

        elif choice=="7":
            break

        else:
            print("Invalid choice")



def total_patients():
    print("Total Patients:",len(patients))


def total_doctors():
    print("Total Doctors:",len(doctors))


def total_appointments():
    print("Total Appointments:",len(appointments))


def billing_report():
    if not bills:
        print("No billing records found")
        return

    total_revenue=0

    for b in bills:
        total_revenue+=b["Total Fee"]

    print("Total Bills:",len(bills))
    print("Total Revenue:",total_revenue)


def pending_payments():
    found=False

    for b in bills:
        if b["Payment Status"].lower()=="pending":
            found=True
            print("\nBill ID:",b["Bill ID"])
            print("Patient ID:",b["Patient ID"])
            print("Amount Due:",b["Total Fee"])

    if not found:
        print("No pending payments")


def medicine_stock_report():
    if not medicines:
        print("No medicines found")
        return

    print("Medicine Stock Report")

    for m in medicines:
        print("Medicine:",m["Medicine Name"])
        print("Quantity:",m["Quantity"])


def low_stock_report():
    found=False

    for m in medicines:
        if m["Quantity"]<=10:
            found=True
            print(m["Medicine Name"],"- Stock:",m["Quantity"])

    if not found:
        print("No medicines with low stock")


def hospital_reports_menu():
    while True:
        print("Hospital Reports")
        print("1. Total Patients")
        print("2. Total Doctors")
        print("3. Total Appointments")
        print("4. Billing Report")
        print("5. Pending Payments")
        print("6. Medicine Stock Report")
        print("7. Low Stock Report")
        print("8. Back to Main Menu")

        choice=input("Enter your choice:")

        if choice=="1":
            total_patients()
        elif choice=="2":
            total_doctors()
        elif choice=="3":
            total_appointments()
        elif choice=="4":
            billing_report()
        elif choice=="5":
            pending_payments()
        elif choice=="6":
            medicine_stock_report()
        elif choice=="7":
            low_stock_report()
        elif choice=="8":
            break
        else:
            print("Invalid choice")

