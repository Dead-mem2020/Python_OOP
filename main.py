class Car:

    """
    Zadejte základní parametry\n
    Cenu auta udáváme v DPH
    """
    # Metoda (def funkce) je v třídách (class)
    # je možnost kontroly vstupních dat které přijdou při instanci do objektu
    # self inicializuje, vyvolává vlastnost 
    def __init__(self, znacka: str, rok: int, model: str, barva: str, prevodovka: str, cena: float):
        self.znacka = str(znacka) #takhle se zajistí vstup pouze správných datových typů
        self.rok = int(rok)
        self.model = str(model)
        self.barva = str(barva)
        self.prevodovka = str(prevodovka)
        self.cena = float(cena)

    

    def cena_bez_dph(self):
        """Vypočítá cenu auta bez DPH"""
        return f" {self.cena * 0.79} Kč"


    def Vypis(self):
        """
        Vypíše základní info o autu
        """
        return f"Nazev auta: {self.znacka}\n Rok výroby: {self.rok}\n Model auta: {self.model}\n Barva vozidla: {self.barva}\n Typ převodovky: {self.prevodovka}\n Cena: {self.cena}Kč\n Cena bez DPH: {self.cena_bez_dph()}"
 
    def priplatkova_vybava(self, vybava: str, cena_vybavy: float):
        """Přidá příplatkovou hodnotu výbavy k autu"""
        return f"Příplatková výbava: {vybava}, cena příplatkové výbavy je: {cena_vybavy} Kč, celková cena auta s příplatkovou výbavou je: {self.cena+self+cena_vybavy} "


#audi = Car("Audi", 1999, "A4", "Stříbrná", "Manuální", 45000) #instance
#skoda = Car("Škoda", 2014, "Superb II", "Bílá", "Manuální", 310000)




seznam_aut = [
    Car("Toyota", 2020, "Corola", "Červená", "Manuální", 250000),
    Car("BMW", 2018, "X5", "Bílá", "Automat", 920000),
    Car("Mercedes-Benz", 2019, "C-class", "Modrá", "Automat", 780000),
    Car("Volkswagen", 2017, "Passat", "Šedá", "Manuální", 450000),
    Car("Škoda", 2021, "Octavia", "Stříbrná", "Automat", 610000),
    Car("Toyota", 2020, "Corolla", "Stříbrná", "Manuální", 400000),
    Car("Škoda", 2015, "Octavia", "Stříbrná", "Manuální", 700000),
    Car("Mercedes-Benz", 2018, "K-Class", "Modrá", "Automat", 800000),
    Car("BMW", 2004, "M2", "Bílá", "Manuální", 200000)
]
  
#print(seznam_aut[0].znacka)



#print(audi.rok)
#print(skoda.model)
#print(audi.Vypis())
#print(skoda.Vypis())
#print(skoda.cena*0.79)
#print(skoda.priplatkova_vybava("Metalíza", 15000))

for auto in seznam_aut:
    print(auto.Vypis())
    print("-" * 94)


#print(seznam_aut)