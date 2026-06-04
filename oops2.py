class Smartphone:
    def __init__(self, model, battery_level=100):
        self.model = model
        self.battery_level = battery_level
    def use_app(self):
        self.battery_level= self.battery_level-20
        if(self.battery_level<=0):
            self.battery_level=0
            print("The phone is dead.")
    def charge(self):
        self.battery_level = 100
    def get_battery(self):
        print(f"Your {self.model} is at {str(self.battery_level)}% charged.")
        return self.battery_level

pixel9=Smartphone("Pixel 9",57)
dead=False
while not dead:
    pixel9.use_app()
    if pixel9.get_battery()==0:
        dead = True
pixel9.charge()
pixel9.get_battery()