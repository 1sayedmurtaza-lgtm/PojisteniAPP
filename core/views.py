import re
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import DataStore  # <--- THIS IS THE FIX

def index(request):
    # This will now work because DataStore is defined!
    return render(request, 'index.html', {'insured_persons': DataStore._pojistenci})

def new_insured(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        
        # Validation for letters and spaces only
        name_regex = r"^[a-zA-Z ]+$"

        if not re.match(name_regex, first_name) or not re.match(name_regex, last_name):
            messages.error(request, "First and Last name must contain only letters.")
            return render(request, 'new_insured.html')

        # Map to your DataStore fields
        new_person = {
            'id': DataStore.get_next_id(),
            'jmeno': first_name,
            'prijmeni': last_name,
            'email': request.POST.get('email'),
            'telefon': request.POST.get('phone'),
            'ulice': request.POST.get('street'),
            'mesto': request.POST.get('city'),
            'psc': request.POST.get('zip'),
            'pojisteni': []
        }
        DataStore._pojistenci.append(new_person)
        return redirect('index')
    return render(request, 'new_insured.html')

def detail(request, id):
    person = DataStore.find_by_id(id)
    return render(request, 'detail.html', {'person': person})

def delete_insured(request, id):
    person = DataStore.find_by_id(id)
    if person in DataStore._pojistenci:
        DataStore._pojistenci.remove(person)
    return redirect('index')

# Add similar logic for edit_insured and add_insurance as needed
def add_insurance(request, id):
    person = DataStore.find_by_id(id)
    if request.method == "POST":
        # Extracting English field names from the form
        new_policy = {
            'type': request.POST.get('insurance_type'),
            'amount': request.POST.get('amount'),
            'subject': request.POST.get('subject'),
            'valid_from': request.POST.get('valid_from'),
            'valid_to': request.POST.get('valid_to'),
        }
        # Assuming your DataStore person object has a list called 'pojisteni'
        # We keep the internal key as 'pojisteni' so the detail page still finds it
        person['pojisteni'].append(new_policy) 
        return redirect('detail', id=person['id'])
    
    return render(request, 'add_insurance.html', {'person': person})

def edit_insured(request, id):
    person = DataStore.find_by_id(id)
    if request.method == "POST":
        # Update the person's data with the new info from the form
        person['jmeno'] = request.POST.get('first_name')
        person['prijmeni'] = request.POST.get('last_name')
        person['email'] = request.POST.get('email')
        person['telefon'] = request.POST.get('phone')
        person['ulice'] = request.POST.get('street')
        person['mesto'] = request.POST.get('city')
        person['psc'] = request.POST.get('zip')
        
        messages.success(request, "Client information updated successfully.")
        return redirect('detail', id=id)
        
    return render(request, 'edit_insured.html', {'person': person})