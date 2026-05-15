# Import csv for create a csv file and store and read data from it
import csv

# Module for read and write data on file
class DB:
    # To avoid duplicate values
    def check_duplicate(id): 
        try:
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','r') as data:
                reader=csv.reader(data)
                for row in reader:
                    if len(row)!=0 and (id==row[1] or id==row[3]):  return False
            return True
        except FileNotFoundError: return True
    
    # Store the User's details
    def store(detail):
        try:
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','a+') as data: 
                account_no = f"ACC{DB.user_count():03d}{detail.name}"
                balance=500        
                ruleswriter = csv.writer(data)
                ruleswriter.writerow([detail.name,account_no,detail.mobile,detail.mail_id,detail.pwd,balance])
            return account_no
        except FileNotFoundError: return True
    
    # To return the user's count
    def user_count():
        row_count=0
        try:
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','r') as data:
                reader = csv.reader(data)
                for row in reader:
                    if row: row_count+=1
            return row_count + 1
        except FileNotFoundError: return True
    
    # Check the user is already have an account
    def authen(mail,pwd): 
        try:
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','r') as data:
                reader=csv.reader(data)
                for row in reader:
                    if len(row)!=0 and mail==row[3] and pwd==row[4]:    return row[1]
            return False
        except FileNotFoundError: return False
    
    # Deposit amount to user's account
    def deposit(user_id,credit):
        updated=[]
        try:
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','r') as data:
                reader=csv.reader(data)
                for row in reader: 
                    if len(row)!=0 and user_id==row[1]:
                        balance=int(row[-1])+credit
                        row[-1]=balance
                    updated.append(row)
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','w') as data:
                writer=csv.writer(data)
                writer.writerows(updated)
            return balance
        except FileNotFoundError: return False
    
    # Withdraw amount from user's account
    def withdraw(user_id,debit):
        updated=[]
        balance=0
        try:
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','r') as data:
                reader=csv.reader(data)
                for row in reader: 
                    if len(row)!=0 and user_id==row[1]: 
                        if int(row[-1])>=debit:
                            balance=int(row[-1]) - debit
                            row[-1]=balance
                        else:   return False
                    updated.append(row)
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','w') as data:
                writer=csv.writer(data)
                writer.writerows(updated)
            return balance
        except FileNotFoundError: return False
    
    # It return the balance amount in account
    def check_balance(id): 
        try:
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','r') as data:
                reader=csv.reader(data)
                for row in reader:
                    if len(row)!=0 and id==row[1]:  return row[-1]
            return False
        except FileNotFoundError: return False
    
    # Transaction between two accounts
    def transaction(transaction_from,transaction_to,transaction_amount):
        try:
            withdraw_result=DB.withdraw(user_id=transaction_from,debit=transaction_amount)
            if withdraw_result is not False:
                if DB.deposit(user_id=transaction_to,credit=transaction_amount):   return True
            else:   return False
        except: return False
    
    # Check the overall bank balance
    def bank_balance(): 
        try:
            balance=0
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','r') as data:
                reader=csv.reader(data)
                for row in reader: 
                    if len(row)!=0:
                        balance+=int(row[-1])
            return balance
        except FileNotFoundError: return False
    
    # Retrieve a particular user's details 
    def user_details(userid): 
        try:
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','r') as data:
                reader=csv.reader(data)
                for row in reader:
                    if len(row)!=0 and userid==row[1]:    return row
            return False
        except FileNotFoundError: return False

    # Delete particular account
    def delete_user_account(userid): 
        try:
            users=[]
            deleted = False
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','r') as data:
                reader=csv.reader(data)
                for row in reader:    
                    if len(row)!=0 and userid==row[1]:    
                        deleted = True
                        continue
                    users.append(row)
            with open('C:\\Users\\KAMAL TAMIL\\Downloads\\Python\\Bank\\customer_details.csv','w') as data:
                writer = csv.writer(data)
                writer.writerows(users)
            return deleted
        except FileNotFoundError: return False