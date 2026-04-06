from django.db import models

class DataStore:
    # This is a static list to hold our data in memory
    _pojistenci = []

    @classmethod
    def get_next_id(cls):
        if not cls._pojistenci:
            return 1
        return max(p['id'] for p in cls._pojistenci) + 1

    @classmethod
    def find_by_id(cls, id):
        for p in cls._pojistenci:
            if p['id'] == id:
                return p
        return None