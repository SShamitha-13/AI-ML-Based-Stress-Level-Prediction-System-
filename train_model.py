import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle
import random

data = []

for i in range(2000):

    gender = random.randint(0,2)
    age = random.randint(0,3)
    employment = random.randint(0,2)
    lonely = random.randint(0,3)
    sleep = random.randint(0,3)
    work = random.randint(0,3)
    exercise = random.randint(0,3)
    anxious = random.randint(0,3)
    trouble_sleep = random.randint(0,2)
    social = random.randint(0,3)
    concentration = random.randint(0,2)
    overthinking = random.randint(0,2)
    restless = random.randint(0,2)
    water = random.randint(0,3)
    heartbeat = random.randint(0,2)
    responsibility = random.randint(0,2)
    financial = random.randint(0,2)
    drained = random.randint(0,2)
    irritated = random.randint(0,2)
    sad = random.randint(0,2)
    support = random.randint(0,3)

    # Better weighted score
    stress_score = (
        lonely*2 + anxious*2 + trouble_sleep*2 +
        social + concentration + overthinking +
        restless + heartbeat + responsibility +
        financial + drained + irritated + sad
    )

    if stress_score <= 15:
        stress_level = 0
    elif stress_score <= 30:
        stress_level = 1
    else:
        stress_level = 2

    row = [
        gender, age, employment, lonely, sleep, work, exercise,
        anxious, trouble_sleep, social, concentration,
        overthinking, restless, water, heartbeat,
        responsibility, financial, drained,
        irritated, sad, support, stress_level
    ]

    data.append(row)

columns = [
    'gender','age','employment','lonely','sleep','work','exercise',
    'anxious','trouble_sleep','social','concentration','overthinking',
    'restless','water','heartbeat','responsibility','financial',
    'drained','irritated','sad','support','stress_level'
]

df = pd.DataFrame(data, columns=columns)

X = df.drop('stress_level', axis=1)
y = df['stress_level']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

pickle.dump(model, open('stress_model.pkl', 'wb'))

print("Model trained successfully!")