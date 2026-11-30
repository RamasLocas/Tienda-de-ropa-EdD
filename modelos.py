class Prenda:
    def __init__(self, codigo, nombre, talle, color, precio, stock):
        self._codigo = codigo.upper().strip()
        self.nombre = nombre
        self.talle = talle
        self.color = color
        self.precio = precio
        self.stock = stock

    @property
    def codigo(self):
        return self._codigo

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor or not valor.strip():
            raise ValueError("El nombre de la prenda no puede estar vacio.")
        self._nombre = valor.strip()

    @property
    def talle(self):
        return self._talle

    @talle.setter
    def talle(self, valor):
        self._talle = valor.upper().strip()

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, valor):
        self._color = valor.strip().capitalize()

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor < 0:
            raise ValueError("El precio no puede ser negativo.")
        self._precio = float(valor)

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, valor):
        if valor < 0:
            raise ValueError("El stock no puede ser negativo.")
        self._stock = int(valor)

    def __str__(self):
        return (f"[{self.codigo}] {self.nombre} | Talle: {self.talle} | "
                f"Color: {self.color} | ${self.precio:,.2f} (Stock: {self.stock})")

    ################## NUEVO CODIGO ##################

    def to_dict(self):
        """Convierte el objeto Prenda a un diccionario para guardarlo en JSON."""
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "talle": self.talle,
            "color": self.color,
            "precio": self.precio,
            "stock": self.stock
        }

    @classmethod
    def from_dict(cls, data):
        """Reconstruye un objeto Prenda a partir de un diccionario leido del JSON."""
        return cls(
            codigo=data["codigo"],
            nombre=data["nombre"],
            talle=data["talle"],
            color=data["color"],
            precio=data["precio"],
            stock=data["stock"]
        )