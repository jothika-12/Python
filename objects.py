class car:
    def __init__(self,model):
        self.model=model
audi=car("A6")
del audi
print(audi.model)