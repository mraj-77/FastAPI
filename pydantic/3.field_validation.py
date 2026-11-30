

from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Annotated, Optional

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cols, value):
        valid_domains = ['hdfc.com', 'icici.com']
        #abc@gmail.com -->[abc, gmail.com] after split
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid email')
        return value


    @field_validator('name')
    @classmethod
    def trasform_name(cols, value):
        return value.upper()


    @field_validator('age', mode='after') # before diya to error ayega kyp ki age string jayega type conversion nhi hoga mode hta do fir bhi chal jayega
    @classmethod
    def validate_age(cols, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100.')

def update_patient_data(patient:Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("updated databadse.")

patient_info = {
    'name':'mr aj', 
    'age':'22', 
    'email':'abc@icici.com',
    'weight':'55.5', 
    'married':True,
    'allergies':['pollen', 'dust'], 
    'contact_details':{'phone':'1234567890'}
}

patient1 = Patient(**patient_info) # validation --> type coercion
update_patient_data(patient1)