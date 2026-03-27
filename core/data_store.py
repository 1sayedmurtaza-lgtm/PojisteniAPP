class Pojistenec:
    def __init__(self, id, jmeno, prijmeni, email, telefon, ulice, mesto, psc):
        self.id = id
        self.jmeno = jmeno
        self.prijmeni = prijmeni
        self.email = email
        self.telefon = telefon
        self.ulice = ulice
        self.mesto = mesto
        self.psc = psc
        self.pojisteni = []  # List to hold insurance policies for this person

class DataStore:
    _pojistenci = []
    _next_id = 1

    @classmethod
    def add(cls, p):
        p.id = cls._next_id
        cls._pojistenci.append(p)
        cls._next_id += 1

    @classmethod
    def get_all(cls):
        return cls._pojistenci

    @classmethod
    def find_by_id(cls, id):
        return next((p for p in cls._pojistenci if p.id == id), None)