class Velosiped:
    def __init__(self, turi):
        self.turi = turi
        self.tezlik = 0
    
    def tezlik_oshir(self, kmh):
        if kmh > 0:
            self.tezlik += kmh
            print(f"🚴 Tezlik oshirildi: {self.tezlik} km/soat")
        else:
            print("Xato: Tezlik musbat bo‘lishi kerak!")
    
    def toxtat(self):
        self.tezlik = 0
        print("🛑 Velosiped to‘xtatildi.")

# Test
v = Velosiped("Mountain Bike")
v.tezlik_oshir(25)
v.tezlik_oshir(15)
v.toxtat()
