# link - https://www.youtube.com/watch?v=eh4e1VJ05Gc

# entities - doctor, patient, TimeSlot, appointments, appScheduler

# doctor : name, id, has availability slots, getSlots, bookSlot, bookNextAvailableSlot

# patient : name, id

# appointment : doc, patient, time

# availability : time slots

from abc import ABC, abstractmethod
import random
import string

class TimeSlot:
    def __init__(self, startTime:str, endTime:str):
        self.startTime = startTime
        self.endTime = endTime

class User(ABC):
    # user name, user id - common attributes for all users
    def __init__(self, name: str):
        self.name = name
        self.id = self._generate_id()
    
    def _generate_id(self) -> str:
        """Generate a random ID using random numbers and letters"""
        random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        return random_part

    def getId(self) -> str:
        return self.id

class Doctor(User):
    def __init__(self, name: str):
        super().__init__(name)
        self.availability_slots = self._initialise_slots()
    
    def _initialise_slots(self):
        return [TimeSlot("0900","0930"),TimeSlot("0930","1000")]

    def get_slots(self):
        return self.availability_slots
    
    def book_slot(self, slot: TimeSlot):
        if slot.startTime in self.availability_slots:
            self.availability_slots.remove(slot)
            return True
        return False

class Patient(User):
    def __init__(self, name: str):
        super().__init__(name)

class Appointment:
    
    def __init__(self, doctor: Doctor, patient:Patient, time:TimeSlot):
        self.doctor = doctor
        self.patient = patient
        self.time = time

class appScheduler:
    # register doctor