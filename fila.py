# ---------------------------
# Pila
# ---------------------------

class Pila:
    def __init__(self):
        self.elementos = []

    def esta_vacia(self):
        return len(self.elementos) == 0

    def apilar(self, elemento):
        self.elementos.append(elemento)

    def desapilar(self):
        if self.esta_vacia():
            raise IndexError("La pila está vacía")
        return self.elementos.pop()

    def cima(self):
        if self.esta_vacia():
            raise IndexError("La pila está vacía")
        return self.elementos[-1]

    def tamaño(self):
        return len(self.elementos)

# ---------------------------
# prueba
# ---------------------------

if __name__ == "__main__":
    pila = Pila()
    
    print("¿Está vacía?", pila.esta_vacia())  # True
    pila.apilar(10)
    pila.apilar(20)
    pila.apilar(30)
    print("Cima de la pila:", pila.cima())  # 30
    print("Tamaño:", pila.tamaño())         # 3

    print("Desapilando:", pila.desapilar()) # 30
    print("Cima nueva:", pila.cima())       # 20
    print("¿Está vacía?", pila.esta_vacia())  # False
