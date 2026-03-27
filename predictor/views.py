from django.shortcuts import render

# Create your views here.

import pickle
import os

# Correct path to model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, 'ml_algorithm', 'model.pkl')

model = pickle.load(open(model_path, 'rb'))

def home(request):
    
    return render(request,"home.html")

def predict(request):
    if request.method == "POST":
        age = int(request.POST['age'])
        bmi = float(request.POST['bmi'])
        activity = float(request.POST['activity'])
        diet = int(request.POST['diet'])
        smoking = int(request.POST['smoking'])
        alcohol = int(request.POST['alcohol'])
        stress = int(request.POST['stress'])
        family = int(request.POST['family'])
        sleep = float(request.POST['sleep'])

        data = [[age, bmi, activity, diet, smoking, alcohol, stress, family, sleep]]

        # Prediction
        prediction = model.predict(data)
        probability = model.predict_proba(data)

        result = int(prediction[0])
        risk = round(probability[0][1] * 100, 2) 

        return render(request, "result.html", {
            "result": result,
            "risk": risk
        })

    return render(request, "prediction.html")




        

def about(request):
    return render(request, "about.html")