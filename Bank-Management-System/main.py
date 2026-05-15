# Import some user defined modules
from user import User
from customer_data import DB

# Bank class inherit the user class for access the data
class Bank(User):
    def __init__(self): pass 
    # This is home page
    def home(self):
        run=True
        while run:
            print('1.Banking \n2.User \n3.Exit')
            choice = User.get(self)
            match choice:
                case 1: run = app.admin()
                case 2: run = app.user()
                case 3: 
                    print('Thank you for visit')
                    run=False
                case _: 
                    print('Invalid Choice') 
                    run=False
    # Admin page
    def admin(self):
        print('1.Login \n2.Back')
        match User.get(self):
            case 1: self.admin_login()
            case 2: return True
            case _: print('Invalid Choice'); return 
    # Admin login with admin_id and password
    def admin_login(self):
        try:
            admin_id=input('Enter User Name: ')
            admin_pwd=int(input('Password: '))
            if admin_id=='adminid' and admin_pwd==int('12345'):
                while True:
                    print('1.Check bank balance \n2.Check count \n3.Check user details \n4.Delete user account \n5.Back')
                    match User.get(self):
                        case 1:
                            # Check the overall bank balance
                            bank_balance=DB.bank_balance()
                            if bank_balance:print(f'Bank Balance : {bank_balance}')
                            else:print('Bank Balance is empty!!')
                        case 2:
                            # Get how many user are have account on bank
                            user_count=DB.user_count()-1
                            print(f'Your have {user_count} customers')
                        case 3:
                            # Retrieve a particular user's details 
                            user_id=input('Enter userid : ')
                            user_details=DB.user_details(user_id)
                            if user_details:
                                print(f"\n{'User Name':<15}: {user_details[0]}",
                                    f"\n{'User Id':<15}: {user_details[1]}"
                                    f"\n{'Mobile Number':<15}: {user_details[2]}"
                                    f"\n{'MailId':<15}: {user_details[3]}"
                                    f"\n{'Password':<15}: {user_details[4]}"
                                    f"\n{'Balance':<15}: {user_details[5]}")
                            else:   print('Invalid UserId')
                        case 4:
                            # Delete particular account
                            user_id=input('Enter userid : ')
                            user_deleted=DB.delete_user_account(user_id)
                            if user_deleted:    print("\tUser account is deleted")
                            else:   print("\tUser account deleted failed")
                        case 5: return True
                        case _: print('Invalid Choice'); return
            else:   print('Invalid Username or Password'); return
        except ValueError:  print('Invalid input'); return

app=Bank()
app.home()      # Run the application from here