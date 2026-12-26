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
def deleteInvoice(invoiceID):
    pass
    
def editInvoice(invoiceID):
    dbConnection = sqlite3.connect("../db/invoices.db")
    dbCursor = dbConnection.cursor()
    choice = None
    print("""What would you like to edit?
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
    while choice != '11':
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
                pass
            case '11':
                return

    dbConnection.close()
# def selectInvoice(invoiceID):
#     dbConnection = sqlite3.connect("../db/invoices.db")
#     dbCursor = dbConnection.cursor()
#     dbQuery = dbCursor.execute("SELECT * FROM Invoice WHERE invoiceID=?", invoiceID)
#     dbResult = dbQuery.fetchone()
#     if dbResult is None:
#         print("Invoice does not exist.")
#     else:
#         print(dbQuery.fetchone())
#
#     dbConnection.close()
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
                print("Delete an invoice.")
            case "3":
                invoiceID = input("Provide your invoice ID. > ")
                editInvoice(invoiceID)
            # case "c":
            #     userInvoiceID = input("What is the invoice ID? > ")
            #     selectInvoice(userInvoiceID)
            case "4":
                print("Goodbye.")
                break
    
if __name__ == "__main__":
    main()
