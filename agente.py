class AgenteTemperatura:
    def __init__(self, temperatura_desejada, tolerancia=0.5):
        self.temperatura_desejada = temperatura_desejada
        self.tolerancia = tolerancia
        self.estado = "desligado"

    def perceber(self, ambiente):
        return {
            "temperatura_atual": ambiente,
            "temperatura_desejada": self.temperatura_desejada,
            "estado": self.estado
        }

    def calcular_diferenca(self, Ta, Td):
        return Ta - Td

    def decidir(self, percepcao):
        Ta = percepcao["temperatura_atual"]
        Td = percepcao["temperatura_desejada"]

        diferenca = self.calcular_diferenca(Ta, Td)

        if diferenca > self.tolerancia:
            if self.estado == "desligado":
                return "ligar"
            else:
                return "manter"

        elif diferenca < -self.tolerancia:
            if self.estado == "ligado":
                return "desligar"
            else:
                return "manter"

        else:
            return "manter"

    def agir(self, acao):
        if acao == "ligar":
            self.estado = "ligado"
        elif acao == "desligar":
            self.estado = "desligado"

        return self.estado

def executar_cenario(nome, cenario, temperatura_desejada):
    agente = AgenteTemperatura(temperatura_desejada)

    print(f"\n=== {nome} ")
    print(f"Temperatura desejada: {temperatura_desejada}°C\n")

    for i, temp in enumerate(cenario):
        percepcao = agente.perceber(temp)
        acao = agente.decidir(percepcao)
        estado = agente.agir(acao)

        print(f"Leitura {i+1}: {temp}°C | Ação: {acao} | Estado: {estado}")

cenario1 = [24.9, 25.1, 24.8, 25.2]
cenario2 = [30, 32, 35]
cenario3 = [28, 27, 26, 25, 24]

executar_cenario("Oscilação de Temperatura", cenario1, 25)
executar_cenario("Calor extremo", cenario2, 25)
executar_cenario("Resfriamento gradual", cenario3, 25)