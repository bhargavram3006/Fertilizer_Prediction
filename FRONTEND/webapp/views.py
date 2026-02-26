# views.py
from django.shortcuts import render
from .models import predict

def home(request):
    return render(request, 'index.html')

def input(request):
    return render(request, 'input.html')

def output(request):
    if request.method == "POST":
        try:
            # Read form inputs
            Soil_color = str(request.POST.get("Soil_color"))
            Nitrogen = float(request.POST.get("Nitrogen"))
            Phosphorus = float(request.POST.get("Phosphorus"))
            Potassium = float(request.POST.get("Potassium"))
            pH = float(request.POST.get("pH"))
            Rainfall = float(request.POST.get("Rainfall"))
            Temperature = float(request.POST.get("Temperature"))
            Crop = str(request.POST.get("Crop"))
            

            lst = [Soil_color, Nitrogen, Phosphorus, Potassium, pH, Rainfall, Temperature, Crop]

            algo = request.POST.get("algo", "rf")

            # model prediction - returns crop name now
            result_crop = predict(lst, algo)

            return render(request, 'output.html', {"out": result_crop})

        except Exception as e:
            # show a helpful error back to the dev / user
            return render(request, 'output.html', {"out": f"Error: {e}"})

    return render(request, 'input.html')
