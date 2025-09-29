class Pila:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):          
        if not self.is_empty():
            return self.items.pop()
        else:
            return None

    def peek(self):         
        if not self.is_empty():
            return self.items[-1]
        else:
            return None

    def is_empty(self):     
        return len(self.items) == 0

    def mostrar(self):     
        print("Pila:", self.items)



pila = Pila()

pila.push(10)
pila.push(20)
pila.push(30)
pila.push(40)

pila.mostrar()  




