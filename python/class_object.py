class bird:
    def __init__(self,name,colour):
        self.name=name
        self.colour=colour

p = bird("penguin","balck")
print(f"bird is {p.name} and colour is {p.colour}")