from enum import Enum

class AtomType(Enum):
    ISOTYPE = 1
    RADIOACTIVE = 2
    ION = 3
    ANTIMATTER = 4
    STABLE = 5

class Atom:
    def __init__(self, name, mass, neutrons, protons, electrons, atom_type):
        self.name = name
        self.mass = mass
        self.neutrons = neutrons
        self.protons = protons
        self.electrons = electrons
        self.atom_type = atom_type


    def get_name(self):
        return self.name
    
    def get_mass(self):
        return self.mass
    
    def get_neutrons(self):
        return self.neutrons
    
    def get_protons(self):
        return self.protons
    
    def get_electrons(self):
        return self.electrons


    
    def set_name(self, name):
        self.name = name
    
    def set_mass(self, mass):
        self.mass = mass
    
    def set_electrons(self, electrons):
        self.electrons = electrons

   
    def is_neutral(self):
        return self.neutrons == self.electrons

    
    def display(self):
        print(f"Atom: {self.name}, mass={self.mass}, n={self.neutrons}, "
              f"p={self.protons}, e={self.electrons}, type={self.atom_type.name}")

class Molecule:
    def __init__(self, name):
        self.name = name
        self.atoms = []

    def add_atom(self, atom):
        self.atoms.append(atom)


    def sort_by_mass(self):
        self.atoms.sort(key=lambda x: x.mass)


    def display(self):
        print(f"Molecule: {self.name}")
        for atom in self.atoms:
            print(f"   {atom.name}: {atom.mass}")

def find_average_mass(atoms):
    return sum(a.mass for a in atoms) / len(atoms)

def main():
    h = Atom("Hydrogen", 1.0, 0, 1, 1, AtomType.STABLE)
    o = Atom("Oxygen", 16.0, 8, 8, 8, AtomType.STABLE)
    c = Atom("Carbon", 12.0, 6, 6, 6, AtomType.STABLE)

    h.display()
    print()

    mol = Molecule("Sample Molecule")
    mol.add_atom(h)
    mol.add_atom(o)
    mol.add_atom(c)

    mol.display()
    print()

    mol.sort_by_mass()
    mol.display()
    print()

    print("Average mass:", find_average_mass(mol.atoms))
    print("Hydrogen is neutral:", h.is_neutral())

main()
