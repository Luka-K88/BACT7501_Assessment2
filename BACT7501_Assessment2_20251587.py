class requisitionSystem:
    # Create the requisition counter
    counter = 10000

    def __init__(self):
        # Initialize shared data
        self.__details = []


    # Define the requisition and accept inputs
    def add_requisition(self):

        # Generate unique ID
        requisitionSystem.counter += 1
        requisition_id = str(requisitionSystem.counter)


        print("Enter your information: ")

        date = input("Date: ")
        staff_id = input("Staff ID: ")
        staff_name = input("Staff name: ")

        print("Requisition ID:",requisition_id)

        # Collect data: date, staff ID, name, requisition ID
        data = {
            "date":date,
            "staff_id":staff_id,
            "staff_name":staff_name,
            "requisition_id":requisition_id,

            # Set the status to "Pending" by default
            "requisition_status":"Pending"
        }
        self.__details.append(data)

    # Set the total price variable to 0 to begin
        total = 0

    # Ask user to add items and price
        print("Add items")
        item_name = input("Item name: ")
        item_price = float(input("Item price ($): "))

    # Update total
        total = total + item_price

        print("")

    # Ask the user if they would like to add more items
        continue_requisition = input("Add another item (yes/no): ").lower()
        while continue_requisition == "yes":
            item_name = input("Item name: ")
            item_price = float(input("Item price ($): "))
            total = total + item_price
            continue_requisition = input("Add another item (yes/no): ").lower()

            # Add the total to the data dictionary
        data.update({"total":total})
    # Print the total
        print(f"Total: ${total}")


    # Call the method and create variable to use


    print("")


    # Create approval method
    def approve_requisition(self):
        data = self.__details[-1]


    # Create if statement to approve requisition if it is less than $500
        if data["total"] < 500:
            data["requisition_status"] = "Approved"
        reference_number = data["staff_id"] + data["requisition_id"][-3:]
        # Output request response
        print(f"Status: {data['requisition_status']}")
        print(f"Approval Reference Number: {reference_number}")

        data.update({"requisition_status":data["requisition_status"]})
        data.update({"reference_number":reference_number})
    
    def requisition_response(self):
        if len(self.__details) == 0:
            print("No details found")
        else:
            for i, data in enumerate(self.__details):
                if data["requisition_status"] == "Pending":
                    print(i + 1, "|", data["total"], "|", data["requisition_status"], "|", data["reference_number"])
            approval = input("Enter requisition reference number to respond: ")
            for i in self.__details:
                if approval == i["reference_number"]:
                    update_status = input("Enter 'Approved', 'Not approved' or 'Pending': ")
                    data["requisition_status"] = update_status
            print("No reference number found")        
        
    # Method to display requisition objects
    def displayRequisitions(self):
        print("\n===== REQUISITION =====")
        for detail in self.__details:
            print("Requisition ID: ", detail["requisition_id"])
            print("Employee Name: ", detail["staff_name"])
            print("Employee ID: ", detail["staff_id"])
            print("Date: ", detail["date"])
            print("Approval Status: ", detail["requisition_status"])
            print("Reference Number: ", detail["reference_number"])
            print("Requisition Total: $",detail["total"])
            print("---------------")

    # Method to display requisition statistics
    def requisition_statistics(self):
        # Set the number of approved, not approved and pending to 0
        approved = 0
        not_approved = 0
        pending = 0
        for num in self.__details:
            if num["requisition_status"] == "Approved":
                approved += 1
            elif num["requisition_status"] == "Not approved":
                not_approved += 1
            elif num["requisition_status"] == "Pending":
                pending += 1
        print("\n===== REQUISTITION STATISTICS =====")
        print("Number of requisitions: ", len(self.__details))
        print("Approved requisitions: ", approved)
        print("Not approved requisitions: ", not_approved)
        print("Pending requisitions: ", pending)


    def displayMenu(self):
        print("\n===== Main Menu =====")
        print("1. Add Requisition")
        print("2. Approve Requisitions (Managers Only)")
        print("3. View Requisitions")
        print("4. View Statistics")
        print("0. Exit the Program")

    def run(self):
        while True:
            self.displayMenu()
            option = input("Enter option: ")
            print("---------------")
            if option == "1":
                self.add_requisition()
                self.approve_requisition()
            elif option == "2":
                self.requisition_response()
            elif option == "3":
                self.displayRequisitions()
            elif option == "4":
                self.requisition_statistics()
            elif option == "0":
                break
            else:
                print("Invalid option")

system = requisitionSystem()
system.run()
