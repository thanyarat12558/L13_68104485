from django.shortcuts import render
from django.http import HttpResponse
from myapp.models import Person
from django.shortcuts import render, redirect,get_object_or_404
from django.db.models import Q

def index(request):
    all_Person = Person.objects.all()
    return render(request, "index.html", {"all_Person": all_Person})

def about(request):
    return render(request,"about.html")

def form(request):
    return render(request,"form.html")


def addData(request):
    name = request.POST['name']
    age = request.POST['age']
    

    person = Person.objects.create(name=name, age=age)
    person.save()
    
    return redirect('/')

def deleteData(request, person_id):
    person = Person.objects.get(id=person_id)
    person.delete()
    return redirect('/')


def editPage(request, person_id):
    person = Person.objects.get(id=person_id)
    return render(request, 'edit.html', {'person': person})


def updateData(request, person_id):
    name = request.POST['name']
    age = request.POST['age']
    
    person = Person.objects.get(id=person_id)
    person.name = name
    person.age = age
    person.save()
    return redirect('/')

def index(request):
    
    all_Person = Person.objects.all()

  
    query = request.GET.get('q')

    
    if query:
        
        all_Person = all_Person.filter(
            Q(name__icontains=query) | Q(age__icontains=query)
        )

   
    return render(request, "index.html", {"all_person": all_Person})