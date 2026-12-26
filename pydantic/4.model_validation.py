from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict, Annotated, Optional

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
       if model.age > 60 and 'emergency' not in model.contact_details:
           raise ValueError('Emergency contact is required for patients above 60 years old.')
       return model

def update_patient_data(patient:Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("updated databadse.")

patient_info = {
    'name':'mr aj', 
    'age':'65', 
    'email':'abc@icici.com',
    'weight':'55.5', 
    'married':True,
    'allergies':['pollen', 'dust'], 
    'contact_details':{'phone':'1234567890'}
}

patient1 = Patient(**patient_info) # validation --> type coercion
update_patient_data(patient1)