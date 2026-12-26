from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    height: float # m
    weight: float # kg
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @computed_field
    @property
    def calculate_bmi(self) -> float:
        # height_in_meters = self.height / 100  # Convert height from cm to meters
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi

def update_patient_data(patient:Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("BMI:", patient.calculate_bmi)
    print("updated databadse.")

patient_info = {
    'name':'mr aj', 
    'age':'65', 
    'email':'abc@icici.com',
    'weight':'75.2', 
    'height':'1.72',
    'married':True,
    'allergies':['pollen', 'dust'], 
    'contact_details':{'phone':'1234567890'}
}

patient1 = Patient(**patient_info) # validation --> type coercion
update_patient_data(patient1)