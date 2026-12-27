# Small invoice tracker for freelancers.

import sqlite3

def createInvoice():
    dbConnection = sqlite3.connect("../db/invoices.db")
    dbCursor = dbConnection.cursor()


    print("I am going to need some information.")
    name = input("What is the client's name? > ")
    affiliation = input("What company or organization is the client affiliated with? > ")
    services = input("What were the services rendered? > ")
    due_date = input("What is the due date? (mm/dd/yyyy) > ")
    date_issued = input("What was the date issued? (mm/dd/yyyy) > ")
    client_phone_number = input("Whats the client's phone number? > ")
    client_email_address = input("Whats the client's email address? > ")
    client_billing_address = input("Whats the client's billing address? > ")
    invoice_status = input("What is the status? (new/upcoming/paid/overdue) > ")
    amount_due = input("What is the amount due? ($x.xx) > ")

    dbCursor.execute('''INSERT INTO Invoice (
                     fullName,
                     affiliation,
                     services,
                     dueDate,
                     dateIssued,
                     clientPhoneNumber,
                     clientEmailAddress,
                     clientBillingAddress,
                     invoiceStatus,
                     totalAmountDue
                     ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''', (name, affiliation, services, due_date, date_issued, client_phone_number, client_email_address, client_billing_address, invoice_status, amount_due))
    dbConnection.commit()

    print("Invoice created successfully.\n")
    invoiceID = dbCursor.execute('SELECT invoiceID FROM Invoice ORDER BY invoiceID DESC LIMIT 1')
    print(f"Your invoice ID is {invoiceID.fetchone()[0]}") # A tuple will be returned.
    dbConnection.close()
    # ----[END OF FUNCTION]----
def deleteInvoice(invoiceID):
    dbConnection = sqlite3.connect("../db/invoices.db")
    dbCursor = dbConnection.cursor()
    choice = None
    dbResult = dbCursor.execute("SELECT * FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()
    print(f"""
        The invoice you have selected for deletion with invoice ID # {invoiceID}:
        Name: {dbResult[1]} 
        Affiliation: {dbResult[2]}
        Services: {dbResult[3]}
        Due Date: {dbResult[4]}
        Date Issued: {dbResult[5]}
        Client's Phone Number: {dbResult[6]}
        Client's Email Address: {dbResult[7]}
        Client's Billing Address: {dbResult[8]}
        Invoice Status: {dbResult[9]}
        Total Amount Due: {dbResult[10]}
        **************************************************************8
        
        Are you sure you would like to delete this invoice? You will not be able to reverse this action.
    """)
    # dbResult[0] is the invoice ID from SQL.
    choice = input("(y/n) > ")
    match choice:
        case 'y':
            dbCursor.execute("DELETE FROM Invoice WHERE invoiceID = ?", invoiceID)
            dbConnection.commit()
            print("The invoice has been deleted successfully. Returning to main menu...")
            return
        case 'n':
            print(f"You have elected to not delete invoice #{invoiceID}. Returning to menu...")
    dbConnection.close()
    # ----[END OF FUNCTION]----
def editInvoice(invoiceID):
    dbConnection = sqlite3.connect("../db/invoices.db")
    dbCursor = dbConnection.cursor()
    choice = None

    while choice != '11':
        print(f"""You are editing invoice ID #{invoiceID}. Choose a value.
                1) Full Name
                2) Affiliation
                3) Services
                4) Due Date
                5) Date Issued
                6) Client Phone Number
                7) Client Email Address
                8) Client Billing Address
                9) Invoice Status
                10) Amount Due
                11) Return to Main Menu
            """)
        choice = input("Option > ")
        match choice:
            case '1':
                currentNameFromQuery = dbCursor.execute("SELECT fullName FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                newNameValue = input(f"The current value for full name is {currentNameFromQuery}. What is the new value? > ")
                dbCursor.execute("UPDATE Invoice SET fullName = ? WHERE invoiceID = ?", (newNameValue, invoiceID))
                newNameCommitted = dbCursor.execute("SELECT fullName FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                dbConnection.commit()
                print(f"The fullName value with ID {invoiceID} has been changed from {currentNameFromQuery} to {newNameCommitted}")
                return
            case '2':
                currentAffiliationFromQuery = dbCursor.execute("SELECT affiliation FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                newAffiliationValue = input(f"The current value for affiliation is {currentAffiliationFromQuery}. What is the new value? > ")
                dbCursor.execute("UPDATE Invoice SET affiliation = ? WHERE invoiceID = ?", (newAffiliationValue, invoiceID))
                newAffiliationCommitted = dbCursor.execute("SELECT affiliation FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                dbConnection.commit()
                print(f"The affiliation value with ID {invoiceID} has been changed from {currentAffiliationFromQuery} to {newAffiliationCommitted}")
                return
            case '3':
                # services
                currentServicesFromQuery = dbCursor.execute("SELECT services FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                newServicesValue = input(f"The current value for services is {currentServicesFromQuery}. What is the new value? > ")
                dbCursor.execute("UPDATE Invoice SET services = ? WHERE invoiceID = ?", (newServicesValue, invoiceID))
                newServicesCommitted = dbCursor.execute("SELECT services FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                dbConnection.commit()
                print(f"The services value ith ID {invoiceID} has been changed from {currentServicesFromQuery} to {newServicesCommitted}")
                return
            case '4':
                currentDueDateFromQuery = dbCursor.execute("SELECT dueDate FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                newDueDateValue = input(f"The current value for due date is {currentDueDateFromQuery}. What is the new value? > ")
                dbCursor.execute("UPDATE Invoice SET dueDate = ? WHERE invoiceID = ?", (newDueDateValue, invoiceID))
                newDueDateCommitted = dbCursor.execute("SELECT dueDate FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                dbConnection.commit()
                print(f"The due date value with ID {invoiceID} has been changed from {currentDueDateFromQuery} to {newDueDateCommitted}")
            case '5':
                currentDateIssuedFromQuery = dbCursor.execute("SELECT dateIssued FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                newDateIssuedValue = input(f"The current value for date issued is {currentDateIssuedFromQuery}. What is the new value? > ")
                dbCursor.execute("UPDATE Invoice SET dateIssued = ? WHERE invoiceID = ?", (newDateIssuedValue, invoiceID))
                newDateIssuedCommitted = dbCursor.execute("SELECT dateIssued FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                dbConnection.commit()
                print(f"The date issued value with ID {invoiceID} has been changed from {currentDateIssuedFromQuery} to {newDateIssuedCommitted}")
            case '6':
                currentClientPhoneNumberFromQuery = dbCursor.execute("SELECT clientPhoneNumber FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                newClientPhoneNumberValue = input(f"The current value for client phone number is {currentClientPhoneNumberFromQuery}. What is the new value? > ")
                dbCursor.execute("UPDATE Invoice SET clientPhoneNumber = ? WHERE invoiceID = ?", (newClientPhoneNumberValue, invoiceID))
                newClientPhoneNumberCommitted = dbCursor.execute("SELECT clientPhoneNumber FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                dbConnection.commit()
                print(f"The client phone number value with ID {invoiceID} has been changed from {currentClientPhoneNumberFromQuery} to {newClientPhoneNumberCommitted}")
            case '7':
                currentClientEmailAddressFromQuery = dbCursor.execute("SELECT clientEmailAddress FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                newClientEmailAddressValue = input(f"The current value for client email address is {currentClientEmailAddressFromQuery}. What is the new value? > ")
                dbCursor.execute("UPDATE Invoice SET clientEmailAddress = ? WHERE invoiceID = ?", (newClientEmailAddressValue, invoiceID))
                newClientEmailAddressCommitted = dbCursor.execute("SELECT clientEmailAddress FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                dbConnection.commit()
                print(f"The client email address value with ID {invoiceID} has been changed from {currentClientEmailAddressFromQuery} to {newClientEmailAddressCommitted}")
            case '8':
                currentClientBillingAddressFromQuery = dbCursor.execute("SELECT clientBillingAddress FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                newClientBillingAddressValue = input(f"The current value for the client billing address is {currentClientBillingAddressFromQuery}. What is the new value? > ")
                dbCursor.execute("UPDATE Invoice SET clientBillingAddress = ? WHERE invoiceID = ?", (newClientBillingAddressValue, invoiceID))
                newClientBillingAddressCommitted = dbCursor.execute("SELECT clientBillingAddress FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                dbConnection.commit()
                print(f"The client billing address value with ID {invoiceID} has been changed from {currentClientBillingAddressFromQuery} to {newClientBillingAddressCommitted}.")
            case '9':
                currentInvoiceStatusFromQuery = dbCursor.execute("SELECT invoiceStatus FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                newInvoiceStatusValue = input(f"The current value for invoice status is {currentInvoiceStatusFromQuery}. What is the new value? > ")
                dbCursor.execute("UPDATE Invoice SET invoiceStatus = ? WHERE invoiceID = ?", (newInvoiceStatusValue, invoiceID))
                newInvoiceStatusCommitted = dbCursor.execute("SELECT invoiceStatus FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                dbConnection.commit()
                print(f"The invoice status value with ID {invoiceID} has been changed from {currentInvoiceStatusFromQuery} to {newInvoiceStatusCommitted}")
            case '10':
                #amount due
                currentAmountDueFromQuery = dbCursor.execute("SELECT totalAmountDue FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                newAmountDueValue = input(f"The current value for the amount due on this invoice is {currentAmountDueFromQuery}. What is the new value? > ")
                dbCursor.execute("UPDATE Invoice SET totalAmountDue = ? WHERE invoiceID = ?", (newAmountDueValue, invoiceID))
                newAmountDueCommitted = dbCursor.execute("SELECT totalAmountDue FROM Invoice WHERE invoiceID = ?", invoiceID).fetchone()[0]
                print(f"The amount due on this invoice with ID {invoiceID} has been changed from {currentAmountDueFromQuery} to {newAmountDueCommitted}")
            case '11':
                print("Returning to main menu...")
                return

    dbConnection.close()
    # ----[END OF FUNCTION]----
def printMenu():
    print("""Welcome to the Invoice Tracker. How can I be of assistance?
        1) Create an Invoice
        2) Delete an Invoice (Invoice ID required)
        3) Edit an Invoice (Invoice ID required)
        4) Exit
        """)
def main():
    choice = None
    while choice != "4":
        printMenu()
        choice = input("Choose an option from 1 - 4. > ")
        match choice:
            case "1":
                createInvoice()
            case "2":
                invoiceIDForDeletion = input("Provide your invoice ID.");
                deleteInvoice(invoiceIDForDeletion)
            case "3":
                invoiceID = input("Provide your invoice ID. > ")
                editInvoice(invoiceID)
            case "4":
                print("Goodbye.")
                break
    # ----[END OF FUNCTION]----
if __name__ == "__main__":
    main()
