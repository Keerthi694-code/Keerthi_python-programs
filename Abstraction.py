from abc import ABC, abstractmethod

class vehicle(ABC):
    def start(self):
        pass

class car(vehicle):
        def start(self):
            print("car start with key")
        

class bike(vehicle):
        def start(self):
            print("bike start with kick")
        

c= car()
c.start()

d = bike()
d.start()

