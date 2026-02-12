from django.shortcuts import render, redirect

from cakes_app.forms import CakeForm
from cakes_app.models import Cake, Baker


# Create your views here.
def index(request):
    cakes = Cake.objects.all()
    return render(request, template_name="index.html", context={"cakes": cakes})

def add(request):
    print("add===============================================")

    if request.method == "POST":
        form = CakeForm(request.POST, request.FILES)
        if form.is_valid():
            cake = form.save(commit=False)
            cake.baker = Baker.objects.filter(user=request.user).first()
            cake.save()
            return redirect("index")

    elif request.method == "GET":
        form = CakeForm()
        return render(request, template_name="details.html", context={"form": form})

def edit(request, cake_id):
    print("edit===============================")
    cake = Cake.objects.filter(id=cake_id).first()
    if request.method == "POST":
        form = CakeForm(request.POST, request.FILES, instance=cake)
        if form.is_valid():
            cake = form.save(commit=False)
            cake.baker = Baker.objects.filter(user=request.user).first()
            cake.save()
            return redirect("index")

    elif request.method == "GET":
        form = CakeForm(instance=cake)
        return render(request, template_name="details.html", context={"cake": cake, "form": form})