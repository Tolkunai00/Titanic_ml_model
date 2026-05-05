from fastapi import FastAPI
import joblib
import uvicorn
from pydantic import BaseModel

model = joblib.load('model (3).pkl')
scaler = joblib.load('scaler (4).pkl')

titanic_app = FastAPI()

class PersonLiveSchema(BaseModel):
    Pclass: int
    Sex: str
    age: int
    Fare: float
    embarked: str

@titanic_app.post('/titanic/', response_model=dict)
async def person_lives(titanic: PersonLiveSchema):
    titanic_dict = titanic.dict()

    person_sex = titanic_dict.pop('Sex')
    person_sex_1_0 = [
    1 if person_sex  == 'male' else 0
    ]

    person_embarked = titanic_dict.pop('embarked')
    person_embarked_1_0 = [
        1 if person_embarked == 'Q' else 0,
        1 if person_embarked == 'S' else 0
    ]


    titanic_data = (list(titanic_dict.values()) + person_sex_1_0 + person_embarked_1_0 )

    scaler_data = scaler.transform([titanic_data])
    pred = model.predict(scaler_data)[0]
    answer = 'alive' if pred == 1 else 'drowed'
    return {'Answer': answer}


if __name__ == '__main__':
    uvicorn.run(titanic_app, host='127.0.0.1', port=8004)