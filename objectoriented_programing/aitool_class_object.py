

# AItool [name , vendor ,model , chat{} , image_generation{}]


class Aitool:
    name:str
    vendor:str
    model:str
    
    def chat(self):
        print("ai model chating......")
    def image_generation(self):
        print("ai model image genarating.....")


gpt = Aitool()

claude =Aitool()


gpt.chat()
claude.image_generation()