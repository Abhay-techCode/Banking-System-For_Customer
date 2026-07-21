import mysql.connector as mc
import random
db = mc.connect(
    host ="localhost",
    user ="abcr",
    password ="xyz",
    database ="bank"
)

cur = db.cursor()
print("Welcome To banking system.....")
print("-----------------------------------------------------")

sel = int(input("Select :\n1.login\n2.New user Registration : "))
if sel == 1:
    print("-----------------------------------------------------")
    print("Enter Your Credentials:-")
    usern = input("Enter user name : ")
    passs = input("Enter Your Password : ")
    cur.execute("select name,bal from account where name = %s and pass = %s",(usern,passs))
    att = cur.fetchone()
    db.commit()
    if att:
        username , balance = att
        while(True):
            print("-----------------------------------------------------")
            print(f"WELCOME {username}")
            opt = int(input("Select Option : \n1.CHECK_BALANCE\n2.DEBIT\n3.CREDIT\n4.Exit : "))
            print("-----------------------------------------------------")
            match opt:
                case 1:
                    print(f"Your Balance : ${balance}")
                    print("Thank You !")
                case 2:
                    amt = int(input("Enter Amount : "))
                    balance-=amt
                    cur.execute("update account set bal = %s where name = %s",(balance,username))
                    print(f"{amt} Debited Successfully.......")
                    db.commit()
                case 3:
                    amt = int(input("Enter Amount : "))
                    balance+=amt
                    cur.execute("update account set bal = %s where name = %s",(balance,username))
                    print(f"{amt} Credited Successfully.......")
                    db.commit()
                case _:
                    print("Thank You For Visiting......")
                    break



        
    else:
        print("Invalid Crediential Plz Try Again.......")
elif sel == 2:
    print("Welcome To Registration Portal----")
    print("-----------------------------------------------------")
    username = input("Enter Username(Combination of char and nums max size 10) : ")
    passs = input("Create One Strong Password : ")
    balance = int(input("Enter Balance [min=2000 required] : "))
    otp = random.randint(1000,9999)
    print("Your One Time Password : ",otp)
    val = int(input("Enter OTP : "))
    if otp == val:
        cur.execute("insert into account values (%s,%s,%s)",(username,passs,balance))
        db.commit()
        if cur:
            print("-----------------------------------------------------")
            print("Account Created Successfully\nThank You !")
    else:
        print("-----------------------------------------------------")
        print("Sorry for denial plz try Later....")


"""This is a Customer side banking portal demonstartion
    where user can-
        1.Login via credential
        2.Register Themself
    perform all CRUD operations 
    MYSQL database Connectivity done successfully....
    Random module is used for session validation
    what i learn ?
        1.Connection with database
        2.CRUD operations
        3.System validation and workflows
        4.User reqirements and updations

        Thank YOU !
"""
