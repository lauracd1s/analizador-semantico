class AnalizadorSemantico:

    def __init__(self):
        # tabla de símbolos donde guardaremos las variables declaradas
        self.tabla_simbolos = {}

    def declarar_variable(self, tipo, nombre):

        # verificar si la variable ya existe
        if nombre in self.tabla_simbolos:
            print(f"Error semántico: la variable '{nombre}' ya fue declarada")
        else:
            self.tabla_simbolos[nombre] = tipo
            print(f"Variable '{nombre}' declarada correctamente")

    def verificar_variable(self, nombre):

        # verificar si la variable existe
        if nombre not in self.tabla_simbolos:
            print(f"Error semántico: la variable '{nombre}' no fue declarada")

    def analizar_asignacion(self, variable, expresion):

        # verificar si la variable de la izquierda fue declarada
        self.verificar_variable(variable)

        # dividir la expresión
        partes = expresion.split()

        for p in partes:
            if p.isalpha():  # si es una variable
                self.verificar_variable(p)

    def analizar_linea(self, linea):

        partes = linea.split()

        # declaración
        if partes[0] == "int":
            self.declarar_variable("int", partes[1])

        # asignación
        elif "=" in linea:
            variable = partes[0]
            expresion = " ".join(partes[2:])
            self.analizar_asignacion(variable, expresion)


# Código de prueba
codigo = [
    "int x",
    "int y",
    "x = 5",
    "y = x + 3",
    "z = 10"
]

analizador = AnalizadorSemantico()

for linea in codigo:
    analizador.analizar_linea(linea)