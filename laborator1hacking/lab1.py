# 1. Clasa Părinte (Baza)
class Angajat:
    def __init__(self, nume, salariu):
        self.nume = nume
        self.salariu = salariu

    def lucreaza(self):
        return f"{self.nume} își îndeplinește sarcinile de serviciu."

    def afiseaza_fluturas(self):
        return f"Angajat: {self.nume} | Salariu lunar: {self.salariu} RON"

# 2. Clasa Copil (Moștenirea)
class Manager(Angajat):
    def __init__(self, nume, salariu, echipa=None):
        # Folosim super() pentru a seta numele și salariul în clasa părinte
        super().__init__(nume, salariu)
        if echipa is None:
            self.echipa = []
        else:
            self.echipa = echipa

    def adauga_om(self, angajat):
        if angajat not in self.echipa:
            self.echipa.append(angajat)
            return f"{angajat.nume} a fost adăugat în echipa lui {self.nume}."

    # Suprascriem metoda lucreaza pentru a fi specifică unui manager
    def lucreaza(self):
        return f"{self.nume} este într-o ședință și coordonează echipa."

    def afiseaza_echipa(self):
        nume_membri = [membru.nume for membru in self.echipa]
        return f"Echipa managerului {self.nume}: {', '.join(nume_membri)}"

# Creăm angajați simpli
ion = Angajat("Ion Popescu", 5000)
ana = Angajat("Ana Radu", 5500)

# Creăm un manager
seful = Manager("Director Mihai", 12000)

# Managerul adaugă angajații în echipa sa
print(seful.adauga_om(ion))
print(seful.adauga_om(ana))

print("-" * 30)

print(ion.lucreaza())
print(seful.lucreaza())
print(seful.afiseaza_fluturas())
print(seful.afiseaza_echipa())