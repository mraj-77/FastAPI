#####      Type Validation  --------------


##### basic pydantic model #####

from pydantic import BaseModel
from typing import List, Dict

class Patient(BaseModel):
    name: str
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

def insert_patient_data(patient:Patient):

    print(patient.name)
    print(patient.age)
    print("Inserted into databadse.")

patient_info = {'name':'mr aj', 'age':'22', 'weight':'55.5', 'married':True,
                'allergies':['pollen', 'dust'], 'contact_details':{'email':'abc@gmail.com', 'phone':'1234567890'}}

patient1 = Patient(**patient_info)
insert_patient_data(patient1)



#####     Optional     #####
from typing import List, Dict, Optional


class Patient(BaseModel):
    name: str
    age: int
    weight: float
    married: Optional[bool] = False
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

def insert_patient_data(patient:Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("Inserted into databadse.")

patient_info = {'name':'mr aj', 'age':'22', 'weight':'55.5', 'married':True,
                'contact_details':{'email':'abc@gmail.com', 'phone':'1234567890'}}

patient1 = Patient(**patient_info)
insert_patient_data(patient1)





#####     Data validation   -----------------




from pydantic import BaseModel, EmailStr, AnyUrl
from typing import List, Dict, Optional


class Patient(BaseModel):
    name: str
    email: EmailStr
    linkedin: AnyUrl
    age: int
    weight: float
    married: Optional[bool] = False
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]


def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print(patient.email)
    print("Inserted into database.")


patient_info = {
    'name': 'mr aj',
    'email': 'abc@gmail.com',
    'linkedin':'http://linkedin.com/123',
    'age': '22',
    'weight': '55.5',
    'married': True,
    'contact_details': {'phone': '1234567890'}
}

patient1 = Patient(**patient_info)
insert_patient_data(patient1)