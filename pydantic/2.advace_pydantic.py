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




from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional


class Patient(BaseModel):
    name: str = Field(max_length=50)
    email: EmailStr
    linkedin: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: float = Field(gt=0)
    married: Optional[bool] = False
    allergies: Optional[List[str]] = Field(default=None, max_length=5) # 5 se jyada add nhi kar payega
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
    'email': 'abc@gmail.com', # @ cant remove
    'linkedin':'http://linkedin.com/123', #http cant remove
    'age': '22', # not minua and 120 se jyada
    'weight': '55.5', # minus not working 
    'married': True,
    'contact_details': {'phone': '1234567890'}
}

patient1 = Patient(**patient_info)
insert_patient_data(patient1)



#####   How to attached meta data   --------------------------


from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, title='Name of the patient',
                                description='give the patient name less than 50 Character', examples=['aj', 'mr'])]
    email: EmailStr
    linkedin: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=None, description='is the patient married or not?')]
    allergies: Annotated[Optional[List[str]] , Field(default=None, max_length=5)]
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
    'email': 'abc@gmail.com', # @ cant remove
    'linkedin':'http://linkedin.com/123', #http cant remove
    'age': '22', # not minua and 120 se jyada
    'weight': 55.5, # not accept string value
    'married': True,
    'contact_details': {'phone': '1234567890'}
}

patient1 = Patient(**patient_info)
insert_patient_data(patient1)


