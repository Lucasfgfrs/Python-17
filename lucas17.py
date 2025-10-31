class Caneta:
    def __init__(self, cor):
        self.cor_tint = cor

    
    @property
    def cor(self):
        return self.cor_tint

nome = Caneta("Azul")
print(nome.cor)
print(nome.cor)
print(nome.cor)
print(nome.cor)