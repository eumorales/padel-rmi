class Jogada:

    # Classe que define os atributos e garante serialização

    def __init__(self, nome_fundamento, zona, resultado):

        fundamentos = {"vo": "Voleio", "sm": "Smash", "ba": "Bandeja"}
        zonas = {"z1": "Zona1", "z2": "Zona2", "z3": "Zona3"}
        resultados = {"p": "Ponto", "e": "Erro"}
        
        self.nome_fundamento = fundamentos.get(nome_fundamento, nome_fundamento)
        self.zona = zonas.get(zona, zona)
        self.resultado = resultados.get(resultado, resultado)
        
    def __repr__(self):
        return f'Jogada("{self.nome_fundamento}", "{self.zona}", "{self.resultado}")'
        
    def para_dicionario(self):
        return {
            "nomeFundamento": self.nome_fundamento,
            "zona": self.zona,
            "resultado": self.resultado
        }