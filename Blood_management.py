#
class Blood_bank:
    Blood_bank_name='Noida Blood Bank'
    Stored_Bloods='O Positive, AB Positive, O Negative, AB Negative, B Positive, A Positive'
    Location='Noida'
    
    def __init__(self,blood_group):
        self.Blood_group=blood_group
        self.Blood_donar_list=[]
        self.Units_of_Blood=0
    @classmethod
    def Access_Blood_bank_details(cls):
        print(f'Name of Blood Bank: {cls.Blood_bank_name}\nTypes of Blood Stored in Blood bank: {cls.Stored_Bloods}\nLocation of Blood Bank: {cls.Location}')
    @classmethod
    def Modify_Blood_bank_Bank_details(cls):
        cls.Blood_bank_name=input('Enter here new blood bank name: ')
        cls.Stored_Bloods=input('Enter here name of stored bloods: ')
        cls.Location=input('Enter here the location of new blood bank: ')
        print('Blood Bank details updated sucessfully...')
        cls.Access_Blood_bank_details()
    def Access_object_details(self):
        print(f'Blood Group: {self.Blood_group}\nList of Donor: {self.Blood_donar_list}\nUnites of Blood in the Blood Bank: {self.Units_of_Blood}')
    def Access_units_of_blood(self):
        print(f'Units of Blood in the Blood Bank: {self.Units_of_Blood}')
    def Access_list_of_donors(self):
        print(f'List od Donor: {self.Blood_donar_list}')
    def incresed_Units_of_blood(self):
        self.Units_of_Blood+=1
        print('Add One Units Of Blood Sucessfull: ')
        self.Access_units_of_blood()
    def decreased_Units_of_blood(self):
        self.Units_of_Blood-=1
        print('Remove One Units Of Blood Sucessfull: ')
        self.Access_units_of_blood()
    
    def Add_Donors(self):
        self.Blood_donar_list.append(input('Enter here new Donor Name: '))
        print('Donor Add SucessFully: ')
        self.Access_list_of_donors()
        self.incresed_Units_of_blood()
    def Remove_donors(self):
        self.Blood_donar_list.remove(input('Enter the name of donor for removed: '))
        print('Donor Removed  SucessFully: ')
        self.Access_list_of_donors()
        self.decreased_Units_of_blood()
        

    
O_Positive=Blood_bank('O Positive')
# Blood_bank.Access_Blood_bank_details()
# Blood_bank.Modify_Blood_bank_Bank_details()
while True:
    print('Enter 1 for Blood Bank information: \n'\
          'Enter 2 for Blood Information: \n'\
          'Enter 3 for Add Donor Name: \n'\
          'Enter 4 for Remove Donor Name: \n'\
          'Enter 5 for exit ')
    choice=int(input('Enter Your Choice: '))
    if choice==1:
        print('=='*20)
        Blood_bank.Access_Blood_bank_details()
        print('=='*20)
    elif choice==2:
        print('=='*20)
        O_Positive.Access_object_details()
        print('=='*20)
    elif choice==3:
        print('=='*20)
        O_Positive.Add_Donors()
        print('=='*20)
    elif choice==4:
        print('=='*20)
        O_Positive.Remove_donors()
        print('=='*20)
    elif choice==5:
        print('=='*20)
        print('Thank You for Visiting....')
        print('=='*20)
        break
    else:
        print('=='*20)
        print('Invalid Choice please enter again...')
        print('=='*20)


