# assignment1.py

# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def info(self):
        return f"{self.brand} {self.model}"

# Subclass
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)   # Call constructor of Device
        self.os = os
        self.storage = storage
    
    def call(self, number):
        print(f"📞 Calling {number} from {self.info()}...")

    def install_app(self, app):
        print(f"📲 Installing {app} on {self.info()}...")

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S23", "Android", "256GB")
phone1.call("+254700123456")
phone1.install_app("WhatsApp")
