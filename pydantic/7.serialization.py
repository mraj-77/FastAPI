from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address
    study: str = 'MBBS'

address_dict = {
    'city': 'New York',
    'state': 'NY',
    'pin': '10001'
}

address1 = Address(**address_dict)

patient_dict = {
    'name': 'John Doe',
    'gender': 'Male',
    'age': 30,
    'address': address1
}

patient1 = Patient(**patient_dict)

temp = patient1.model_dump()
print(temp)
print(type(temp))

jn = patient1.model_dump_json()
print(jn)
print(type(jn))

temp1 = patient1.model_dump(include={'name', 'gender'})
print(temp1)
print(type(temp1))

temp1 = patient1.model_dump(exclude={'name', 'gender'})
print(temp1)
print(type(temp1))

temp2 = patient1.model_dump(exclude={'address':['state']})
print(temp2)
print(type(temp2))

exp = patient1.model_dump(exclude_unset=False)
print(exp)

exp = patient1.model_dump(exclude_unset=True)
print(exp)
