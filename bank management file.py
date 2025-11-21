# from pathlib import Path
# import json
# import random
# import string

# class Bank:
#     database = 'database.json'
#     data= []
#     try:
#         if Path(database).exists():
#             with open(database) as fs:
#                 data = json.loads(fs.read())
#         else:
#             print("An error occured")
#     except Exception as err:
#         print(f"An error occured as {err}")

#     @classmethod
#     def __update(cls):
#         with open(cls.database,'w') as fs:
#             fs.write(json.dumps(cls.data))

#     @staticmethod
#     def __account():
#         alpha = random.choices(string.ascii_letters,k=5)
#         digits = random.choices(string.digits,k=4)
#         id = alpha + digits
#         random.shuffle(id)
#         return "".join(id)

#     def createaccount(self):
#         d={
#             "name": input("tell your name:"),
#             "email":input("tell your email"),
#             "phone_no":int(input("tell your phone_no")),
#             "pin":int(input("tell your pin(4 digits):")),
#             "Account_no": Bank.__account()
#             ,"money":0
#         }
#         print(f"please note doen the account no :{d["Account_no"]}")
#         if len(str(d['pin'])) !=4:
#             print("review your pin")
#         elif len(str(d['phone_no'])) !=10:
#             print("review your phone_no")
#         else:
#             Bank.data.append(d)
#             Bank.__update()

#     def Depositemoney(self):
#         Accno = input("tell your account no:")
#         pin = int(input("your pin:"))
#         user_data =[i for i in Bank.data if i["Account_no"] ==Accno and i['pin']==pin]         
#         if not user_data:
#             print("user not found")
#         else:
#             amount = int(input("Tell your amount"))
#             if amount<=0:
#                 print("Invalid amount")
#             elif amount>10000:
#                 print("Greater than 10000")     
#             else:
#                 user_data[0]['money']+=amount
#                 Bank.__update()
#                 print("Amount Credited")   
#     def withdraw(self):
#         Accno = input("tell your account no:")
#         pin = int(input("your pin:"))
#         user_data =[i for i in Bank.data if i["Account_no"] ==Accno and i['pin']==pin]         
#         if not user_data:
#             print("user not found")
#         else:
#             amount = int(input("Tell your amount"))
#             if amount>user_data[0]['money']:
#                 print("low balance")
#             else:
#                 user_data[0]['money']-=amount
#                 Bank.__update()
#                 print("Amount credited")   
#     def details(self):
#         Accno = input("tell your account no:")
#         pin = int(input("your pin:"))
#         user_data =[i for i in Bank.data if i["Account_no"] ==Accno and i['pin']==pin]         
#         if not user_data:
#             print("user not found")
#         else:
#             for i in user_data[0]:
#                 print(i,user_data[0][i])

#     def update(self):
#         Accno = input("tell your account no:")
#         pin = int(input("your pin:"))
#         user_data =[i for i in Bank.data if i["Account_no"] ==Accno and i['pin']==pin]
#         if not user_data:
#             print("User not found")
#         else:
#             print("User found \n Pin cannot be change")
#             print("Now update your details and skip it if you don't want to update")
#             new_data={
#             "name": input("tell your  new name:"),
#             "email":input("tell your  new email"),
#             "phone_no":(input("tell your new phone_no")),
#             "pin":(input("tell your new pin(4 digits):")),
#             }
#             for i in new_data:
#                 if new_data[i]=="":
#                     new_data[i]=user_data[0][i]
#             for i in user_data:
#                 if user_data[0][i]==new_data[i]:
#                     continue
#                 else:


#             Bank.__update


                
            

# user =Bank()
# while True:
#     print("press 1 for creating an account")
#     print("press 2 to deposite money")
#     print("Press 3 for withdraw money")
#     print("Press 4 for details")
#     print("Press 5 for update")
#     print("press 7 for Exits")
#     check = int(input("tell your choice :"))

    
#     if check ==1:
#         user.createaccount()
#     if check==2:
#         user.Depositemoney()    
#     if check==3:
#         user.withdraw()
#     if check==4:
#         user.details()
#     if check==5:
#         user.update()
#     if check==7:
#         break

from pathlib import Path
import json
import random
import string
class Bank:
    DataBase = 'DataBase.json'
    data = []

    try:
        if Path(DataBase).exists():
            with open(DataBase) as fs:
                data = json.loads(fs.read())
        else:
            print("Sorry, we are facing some issues.")                                              

    except Exception as err:
        print(f"An error occured as {err}.")

    @classmethod
    def __update(cls):
        with open(cls.DataBase, 'w') as fs:
            fs.write(json.dumps(cls.data))
    @staticmethod
    def __accountno():
        alpha = random.choices(string.ascii_letters, k = 5)
        digits = random.choices(string.digits, k = 4)
        id = alpha + digits
        random.shuffle(id)
        return "".join(id) #["".join is used to convert list into string]

    def create_account(self):
        d = {
            "Name": input("Please enter your name: "),
            "Email": input("Please enter your email: "),
            "Phone No.": input("Please enter your phone number: "),
            "Pin": int(input("Pease enter your pin (4 digits)")),
            "Account No.": Bank.__accountno(),
            "Balance": 0
            }
        print(f"please note down account number :{d['Account No.']}")

        if len(str(d["Pin"])) != 4:
            print(f"Please review your pin.")

        elif len(str(d["Phone No."])) != 10:
            print("Please review your phone no.")
        
        else:
            Bank.data.append(d)
            Bank.__update()

    def deposite_money(self):
        AccNo = input("Please enter your account number: ")
        Pin = int(input("Enter your pin: "))
        user_data = [i for i in Bank.data if i['Account No.'] == AccNo and i['Pin'] == Pin]
        
        if not user_data:
            print("User not found.")
        else:
            amount = int(input("Enter amount to be deposited: "))
            if amount <= 0:
                print("Invalid amount.")
            elif amount > 10000:
                print("Amount greater than 10000")
            else:
                user_data[0]['Balance'] += amount
                Bank.__update()
                print("Amount credited.")

    def withdraw_money(self):
        AccNo = input("Please enter your account number: ")
        Pin = int(input("Enter your pin: "))
        user_data = [i for i in Bank.data if i['Account No.'] == AccNo and i['Pin'] == Pin]
        
        if not user_data:
            print("User not found.")
        else:
            amount = int(input("Enter amount to be withdrw: "))
            if amount <= 0:
                print("Invalid amount.")
            elif amount > 10000:
                print("Amount greater than 10000")
            else:

                if user_data[0]['Balance'] < amount:
                    print("Insufficient Balance")
                else:
                    user_data[0]['Balance'] -= amount
                    Bank.__update()
                    print("Amount debited.")

    def details(self):
        AccNo = input("Please enter your account number: ")
        Pin = int(input("Enter your pin: "))
        user_data = [i for i in Bank.data if i['Account No.'] == AccNo and i['Pin'] == Pin]
        
        if not user_data:
            print("User not found.")
        else:
            for i in user_data[0]:
                if i == "Pin": #[To not show pin]
                    continue
                else:
                    print(f"{i}: {user_data[0][i]}")

    def update_details(self):
        AccNo = input("Please enter your account number: ")
        Pin = int(input("Enter your pin: "))
        user_data = [i for i in Bank.data if i['Account No.'] == AccNo and i['Pin'] == Pin]
        if not user_data:
            print("User not found.")
        else:
            print("You cannot change account number.")
            print("Now you can update your details and skip it if you don't want to update.")
            new_data = {
                "Name": input("Enter your new name: "),
                "Email": input("Enter your new email: "),
                "Phone No.": input("Enter your new phone number: "),
                "Pin": input("Enter your new pin: ")
            }
            for i in new_data:
                if new_data[i] == "":
                    new_data[i]= user_data[0][i]
                else:
                    user_data[0][i] = new_data[i]
            print(new_data)
            new_data["Account No."] = user_data[0]["Account No."]
            new_data["Balance"] = user_data[0]["Balance"]

            for i in user_data[0]:
                if user_data[0][i] == new_data[i]:
                    continue
                else:
                    if new_data[i].isnumeric():
                        user_data[0][i] = int(new_data[i])
                    else:
                        user_data[0][i] = new_data[i]
            print("user_data")
            Bank.__update()
            print("Data Updated")

    def delete_account(self):
        AccNo = input("Please enter your account number: ")
        Pin = int(input("Enter your pin: "))

        for i in Bank.data:
            if i["Account No."]==AccNo and i["Pin"]==Pin:
                Bank.data.remove(i)
        Bank.__update()



user = Bank()
print("Press 1 for creating an account.")
print("Press 2 to deposit money.")
print("Press 3 to withdraw money.")
print("Press 4 for details.")
print("Press 5 for updating the details.")
print("Press 6 for deleting the account.")

check = int(input("Enter your choice :- "))

if check == 1:
    user.create_account()

if check == 2:
    user.deposite_money()

if check == 3:
    user.withdraw_money()

if check == 4:
    user.details()

if check == 5:
    user.update_details()

if check == 6:
    user.delete_account()