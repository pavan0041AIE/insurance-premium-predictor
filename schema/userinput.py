from pydantic import BaseModel,Field,computed_field
from config.city_tier import tier_1_cities,tier_2_cities
from typing import Annotated, Literal ,Literal

# Pydantic model to validate incoming data
class UserInput(BaseModel):
    age: Annotated[int,Field(...,gt=0,lt=120,description='Age of the usr')]
    weight: Annotated[float,Field(...,gt=0,description='Weight oif the user')]
    height: Annotated[float,Field(...,gt=0,lt =2.5,description='Height of the user')]
    income_lpa: Annotated[float,Field(...,gt=0,description='Anual salary of the user in lpa')]
    smoker:Annotated[bool,Field(...,description='Is user a Smoker')]
    city: Annotated[str,Field(...,description='The city of the user where the user belongs to')]
    occupation: Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'],Field(description='Ocupationof the User')]

    # We make new bmi function
    @computed_field
    @property
    def bmi(self)->float:
        return round(self.weight/(self.height)**2 ,2)

    # We make new LifeStayle function
    @computed_field
    @property
    def lifestyle_risk(self)->str:
        if self.smoker and self.bmi >30:
            return'high'
        elif self.smoker or self.bmi > 27:
            return'medium'
        else:
            return'low'

    # We make new age Group function
    @computed_field
    @property
    def age_group(self)->str:
        if self.age <25:
            return'young'
        elif self.age <45:
            return'adult'
        elif self.age < 60:
            return 'middle_aged'
        return 'senior'

    # # We make new City tier function
    @computed_field
    @property
    def city_tier(self)->int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3

