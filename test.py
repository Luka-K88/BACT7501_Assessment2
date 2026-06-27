class requisitionSystem:
    def __init__(self):
        # Initialize shared data
        self.__details = []


    # Define the requisition and accept inputs
    def add_requisition(self):
        print("Enter your information: ")

        date = input("Date: ")
        staff_id = input("Staff ID: ")
        staff_name = input("Staff name: ")


    # Create the requisition counter
        counter = 10000
        requisition_id = str(counter + 1)
        str(requisition_id)
        print("Requisition ID:",requisition_id)

        # Collect data: date, staff ID, name, requisition ID
        data = {
            "date":date,
            "staff_id":staff_id,
            "staff_name":staff_name,
            "requisition_id":requisition_id
        }
        self.__details.append(data)

    # Create a break in the output
        print("")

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
        
    # Print the total
        print(f"Total: ${total}")

    # Return total to use in second method
        return total, staff_id, requisition_id, staff_name, date

    # Call the method and create variable to use
    total, staff_id, requisition_id, staff_name, date = add_requisition()


    print("")


    # Create approval method
    def approve_requisition(self, total, staff_id, requisition_id):
        
    # Set the function to "Pending" by default
        requisition_status = "Pending"

    # Create if statement to approve requisition if it is less than $500
        if total < 500:
            requisition_status = "Approved"
        reference_number = staff_id + requisition_id[-3:]
    # Output request response
        print(f"Total: ${total}")
        print(f"Status: {requisition_status}")
        print(f"Approval Reference Number: {reference_number}")

    # Return the method to reuse variables
        return total, staff_id, requisition_id, requisition_status, reference_number
    
    def requisition_response(self, requisition_status):
        response = input("Enter 1 to approve requisition, or 2 to decline requisition: ").lower()
        if response == "yes":
            print("Requisition approved")
            requisition_status = "Approved"
        else:
            print("Requisition not approved")
            requisition_status = "Not approved"

    def run(self):
        while True:
            self.display_menu()
            option = input("Enter option: ")

            if option == "1":
                self.add_requisition()
            elif option == "2":
                self.approve_requisition()
            elif option == "3":
                self.requisition_response()

system = requisitionSystem()

