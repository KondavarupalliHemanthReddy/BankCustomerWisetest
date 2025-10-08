class savingAcc:
    def __init__(self):
        self.pin='1234'
        self.bal=500
        self.l={'freeze':False,'ATMRequest':False,'active':True,'CheckBookRequest':False}
    def accCreate(self):
        name=input("enter name")
        self.l[name]=name
        print("account has been created")
    def withdraw(self):
         p=input("enter your pin")
         if self.l['active']==True and p==self.pin:
            amt=int(input("enter money to withdraw"))
            if self.bal>=amt:
                self.bal-=amt
                print("successfully drawn")
            else:
                print("u entered more than available")
         else:
             print("ur account is frozen")
            
    def deposit(self):
        if self.l['active']==True and self.bal>0:
            amt=int(input("enter money to deposit"))
            self.bal+=amt
            print("successfully deposited")

    def check_bal(self):
        p=input("enter your pin")
        if p==self.pin and self.l['active']==True:
            print("total balance is",self.bal)
        
        else:
            print("you enterded wrong pin or ur account is frozen")
    def ATMRequest(self):
        if self.l['ATMRequest']==True:
            print("requested successfully")
        else:
            self.l['ATMRequest']=False
            print("approved request")
    def ChequeBookrequest(self):
        if self.l['CheckBookRequest']==True:
            print("requested alredy ")
        else:
            self.l['CheckBookRequest']=True
            print("approved request")
    def freezeAcc(self):
        if self.l['freeze']==False:
            self.l['freeze']=True
            print("succesfully frozen")
        else:
            print("already frozen")
    def UnfreezeAcc(self):
        if self.l['freeze']==True:
            self.l['freeze']=False
            print("succesfully UNfreezen")
        else:
            print("already UNfreeze")
obj=savingAcc()
print("**********welcome*************")
while 1:
    print("1.account_creation\n2.deposit\n3.withdraw\n4.check_balance\n5.freeze accout\n6.unfreeze\n7.checkbookrequest\n8.atmRequest/9.exit")
    inp=int(input('enter ur choice'))
    if inp==1:
        obj.accCreate()
    
    elif inp==2:
        obj.deposit()
    elif inp==3:
        obj.withdraw()
    elif inp==4:
        obj.check_bal()
    elif inp==5:
        obj.freezeAcc()
    elif inp==6:
        obj.UnfreezeAcc()
    elif inp==7:
        obj.ChequeBookrequest()
    elif inp==8:
        obj.ATMRequest()
    else:
        print("thanku visit again")
        break


    

    
    
    






