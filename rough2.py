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
        return "".join(id) #[]"".join is used to convert list into string]

    def createaccount(self):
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
        Pin = input("Enter your pin: ")
        user_data = [i for i in Bank.data if i['Account_no'] == AccNo and i['Pin'] == Pin]
        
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

    

user = Bank()
print("Press 1 for creating an account.")
print("Press 2 to deposit money.")
print("Press 3 to withdraw money.")
print("Press 4 for details.")
print("Press 5 for updating the details.")
print("Press 6 for deleting the account.")

check = int(input("Enter your choice :- "))

if check == 1:
    user.createaccount()

if check == 2:
    user.deposite_money()