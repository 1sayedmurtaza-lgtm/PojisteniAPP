from django.shortcuts import render, redirect
from .data_store import DataStore, Pojistenec
import re  # Add this import at the very top of views.py
from django.contrib import messages # To show error messages




def index(request):
    # This shows the list of everyone
    return render(request, 'index.html', {'pojistenci': DataStore.get_all()})



def novy_pojistenec(request):
    if request.method == "POST":
        # .strip() removes accidental spaces at the very beginning or end
        jmeno = request.POST.get('jmeno', '').strip()
        prijmeni = request.POST.get('prijmeni', '').strip()

        # REGEX: Start to end, only letters (A-Z) and Czech characters. 
        # No dots, no commas, no numbers.
        valid_pattern = r"^[a-zA-ZáéíóúýčďěňřšťžÁÉÍÓÚÝČĎĚŇŘŠŤŽ ]+$"

        # Check both fields
        if not re.match(valid_pattern, jmeno) or not re.match(valid_pattern, prijmeni):
            messages.error(request, "Jméno a příjmení nesmí obsahovat čísla, tečky ani jiné znaky.")
            return render(request, 'novy_pojistenec.html')

        # If it passes, save it to your DataStore
        # ... (Your existing code to save the person) ...
        return redirect('index')
    
    return render(request, 'novy_pojistenec.html')

def detail(request, id):
    # This finds the specific person to show their details
    person = DataStore.find_by_id(id)
    return render(request, 'detail.html', {'person': person})
from django.shortcuts import render, redirect, get_object_or_404
from .data_store import DataStore

# 1. DELETE logic
def odstranit_pojistence(request, id):
    person = DataStore.find_by_id(id)
    if person:
        DataStore._pojistenci.remove(person)
    return redirect('index')

# 2. EDIT logic
def editovat_pojistence(request, id):
    person = DataStore.find_by_id(id)
    if request.method == "POST":
        person.jmeno = request.POST.get('jmeno')
        person.prijmeni = request.POST.get('prijmeni')
        person.email = request.POST.get('email')
        person.telefon = request.POST.get('telefon')
        person.ulice = request.POST.get('ulice')
        person.mesto = request.POST.get('mesto')
        person.psc = request.POST.get('psc')
        return redirect('detail', id=person.id)
    return render(request, 'novy_pojistenec.html', {'person': person, 'edit_mode': True})

# 3. ADD INSURANCE logic
def pridat_pojisteni(request, id):
    person = DataStore.find_by_id(id)
    if request.method == "POST":
        pojisteni_data = {
            'typ': request.POST.get('pojisteni'),
            'castka': request.POST.get('castka'),
            'predmet': request.POST.get('predmet'),
            'platnost_od': request.POST.get('platnost_od'),
            'platnost_do': request.POST.get('platnost_do'),
        }
        person.pojisteni.append(pojisteni_data)
        return redirect('detail', id=person.id)
    return render(request, 'pridat_pojisteni.html', {'person': person})

# 4. DELETE INSURANCE logic
def odstranit_pojisteni(request, person_id, pojisteni_index):
    person = DataStore.find_by_id(person_id)
    if person and 0 <= pojisteni_index < len(person.pojisteni):
        person.pojisteni.pop(pojisteni_index)
    return redirect('detail', id=person_id)

# 5. EDIT INSURANCE logic
def editovat_pojisteni(request, person_id, pojisteni_index):
    person = DataStore.find_by_id(person_id)
    if not person or not (0 <= pojisteni_index < len(person.pojisteni)):
        return redirect('detail', id=person_id)
    
    pojisteni = person.pojisteni[pojisteni_index]
    if request.method == "POST":
        pojisteni['typ'] = request.POST.get('pojisteni')
        pojisteni['castka'] = request.POST.get('castka')
        pojisteni['predmet'] = request.POST.get('predmet')
        pojisteni['platnost_od'] = request.POST.get('platnost_od')
        pojisteni['platnost_do'] = request.POST.get('platnost_do')
        return redirect('detail', id=person_id)
    return render(request, 'pridat_pojisteni.html', {'person': person, 'pojisteni': pojisteni, 'edit_mode': True, 'pojisteni_index': pojisteni_index})