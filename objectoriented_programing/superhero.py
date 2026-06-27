
class Superhero:

    name:str     #=> type hind    (not importent in this type of program)
    
    powers:str
    
    universe:str

    def __init__(self,name,powers,universe):

        self.name=name

        self.powers=powers

        self.universe=universe
    def display_attrs(self):
        print(f"name{self.name} superpower {self.powers} universe {self.universe}")


hero_instance1 = Superhero("minnalmurali","run","basil")
hero_instance2= Superhero("iron man","technology","marvel")          #=>object
hero_instance3= Superhero("flash","superspeed","dc")

hero_instance1.display_attrs()
hero_instance2.display_attrs()
hero_instance3.display_attrs()

