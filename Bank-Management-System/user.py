#Import DB for store and get data from storage
from customer_data import DB

#Module for user
class User:
    user_details=[]
    def __init__(self,name,mobile,mail_id,pwd):
        self.name=name
        self.mobile=mobile
        self.mail_id=mail_id
        self.pwd=pwd
        self.n=0
    
    # It return an numeric value as a choice
    def get(self):
        try:    self.n=int(input('Enter Your Choice : '))
        except ValueError: return
        return self.n
    
    # User module is triggerd from main.py
    # For user choose signup and login
    def user(self):
        while True:
            print('1.Signup \n2.Login \n3.Back')
            match User.get(self):
                case 1: self.signup()
                case 2: self.user_login()
                case 3: return True
                case _: print('Invalid Choice'); return
    
    # Get datails from User
    def signup(self):
        try:
            user_details=User(
                        input(f"{'User Name':<15}:"),
                        int(input(f"{'Mobile Number':<15}:")),
                        input(f"{'User MailId':<15}:"),
                        input(f"{'Password':<15}:")
                    )
            # Check the dulicate entry
            if DB.check_duplicate(id=user_details.mail_id):    
                acc_no=DB.store(detail=user_details)
                print(f'Your account number: {acc_no} \nYour Account was created successfully...')
            else:    print('Mail id already signed up...')
            return True
        except ValueError: print('Enter correct values...')
    
    # Authorized users login with mail_id and password
    def user_login(self):
        u_mail=input('Enter your user Mailid: ')
        u_pwd=input('Password: ')
        # Call authen function for check given id is already exist
        user_id=DB.authen(mail=u_mail,pwd=u_pwd)    
        if user_id:
            # User can only do only one option, then they login again
            print('1.Deposit \n2.Withdraw \n3.Transaction \n4.Check Balance \n5.Back')
            match User.get(self):
                case 1:
                    # Deposit the amount
                    credit=int(input('Deposit amount: '))
                    deposited=DB.deposit(user_id=user_id,credit=credit)
                    print(f'Amount Deposited \nAvailable balance : {deposited}')
                case 2:
                    # Withdraw the amount
                    debit=int(input('Withdraw amount : '))
                    withdraw=DB.withdraw(user_id=user_id,debit=debit)
                    if withdraw is not False:    print(f'Amount Debited \nAvailable balance : {withdraw}')
                    else:   print('Insufficient Balance!')
                case 3:
                    # Transaction the amount
                    trans_to=input('Enter account number : ')
                    if not DB.check_duplicate(id=trans_to):
                        trans_amount=int(input('Enter amount for transaction : '))
                        transaction=DB.transaction(transaction_from=user_id,transaction_to=trans_to,transaction_amount=trans_amount)
                        if transaction:   print('Your Transaction Successfull!')
                        else:   print('Insufficient Balance!')                        
                    else:   print('Incorrect Account number!')
                case 4:
                    # Check bank balance by user
                    check_balance=DB.check_balance(id=user_id)
                    print(f'Your Balance Amount : {check_balance}')
                case 5: return True
                case _: print('Invalid Choice')
        else:   print('Unauthorized Login!')