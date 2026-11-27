# why pydantic use

# here age accept string
def insert_patient_data(name, age):

    print(name)
    print(age)
    print("1.Inserted into databadse.")

insert_patient_data('mr aj', 'twentyTwo')


# here age accept string
def insert_patient_data(name:str, age:int):

    print(name)
    print(age)
    print("2.Inserted into databadse.")

insert_patient_data('mr aj', '22')



# here solve all problem but not scable
def insert_patient_data(name:str, age:int):
    if type(name)==str and type(age)==int: 
        print(name)
        print(age)
        print("3.Inserted into databadse.")
    else :
        raise TypeError("Incorrect data type.")

# insert_patient_data('mr aj', '22')
insert_patient_data('mr aj', 22)



# yaha to bas ek hi change tha but jab bare bare funtion hoga to problem hoga jo pydatic solve karata hai
def update_patient_data(name:str, age:int):
    if type(name)==str and type(age)==int: 
        print(name)
        print(age)
        print("4.Updated databadse.")
    else :
        raise TypeError("Incorrect data type.")

update_patient_data('mr aj', 23)




# bahut sara condition lagana pad sakta agar aur bhi data ho to so use pydantic for solution of this problem
def insert_patient_data(name:str, age:int):
    if type(name)==str and type(age)==int:
        if age < 0:
            ValueError("Cant accept negative age")
        else:
            print(name)
            print(age)
            print("5.Inserted into databadse.")
    else :
        raise TypeError("Incorrect data type.")

# insert_patient_data('mr aj', -22)
insert_patient_data('mr aj', 22)




###     NOW START PYDANTIC   ###


# here create pydantic class
from pydantic import BaseModel

class Patient(BaseModel):
    name:str
    age:int

def insert_patient_data(patient:Patient):

    print(patient.name)
    print(patient.age)
    print("6.Inserted into databadse.")

# patient_info = {'name':'mr aj', 'age':'twentyTwo'}
patient_info = {'name':'mr aj', 'age':22}
patient1 = Patient(**patient_info)

insert_patient_data(patient1)


# also here
from pydantic import BaseModel

class Patient(BaseModel):
    name:str
    age:int

def update_patient_data(patient:Patient):

    print(patient.name)
    print(patient.age)
    print("7.Updated databadse.")

# patient_info = {'name':'mr aj', 'age':'twentyTwo'}
#patient_info = {'name':'mr aj', 'age':20}  # ye bhi sahi h
patient_info = {'name':'mr aj', 'age':'20'}
patient2 = Patient(**patient_info)

update_patient_data(patient2)