class Car:

    """
    Zadejte základní parametry\n
    Cenu auta udáváme v DPH
    """

    #je možnost kontroly vstupních dat ktere prijdou při instanci do objektu
    def __init__(self, znacka: str, rok: int, model: str, barva: str, prevodovka: str, cena: float):
        self.znacka = znacka
        self.rok = rok
        self.model = model
        self.barva = barva
        self.prevodovka = prevodovka
        self.cena = cena

    # Metoda je v třídách (class)

    def cena_bez_dph(self):
        return f" {self.cena * 0.79} Kč"


    def Vypis(self):
        """
        Vypíše základní info o autu
        """
        return f"Nazev auta: {self.znacka}\n Rok výroby: {self.rok}\n Model auta: {self.model}\n Barva vozidla: {self.barva}\n Typ převodovky: {self.prevodovka}\n Cena: {self.cena}Kč\n Cena bez DPH: {self.cena_bez_dph}"
 
    def priplatkova_vybava(self, vybava: str, cena_vybavy: float):
        return f"Příplatková výbava: {vybava}, cena příplatkové výbavy je: {cena_vybavy} Kč, celková cena auta s příplatkovou výbavou je: {self.cena+self-cena_vybavy} "


audi = Car("Audi", 1999, "A4", "Stříbrná", "Manuální", 45000)
skoda = Car("Škoda", 2014, "Superb II", "Bílá", "Manuální", 310000)


#print(audi.rok)
#print(skoda.model)
#print(audi.Vypis())
print(skoda.Vypis())
#print(skoda.cena*21 /100)
print(skoda.priplatkova_vybava("Metalíza", 15000))