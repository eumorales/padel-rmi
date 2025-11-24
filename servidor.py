from xmlrpc.server import SimpleXMLRPCServer
from jogada import Jogada 

IP = "localhost"
PORTA = 8000 

def parser_string_jogada(string_jogada):
    try:
        partes = string_jogada.split(';')
        if len(partes) != 3:
            raise ValueError("Formato de string inválido!")
            
        fundamento_sigla, zona_sigla, resultado_sigla = partes
        
        # Cria o objeto do tipo Jogada
        jogada_obj = Jogada(fundamento_sigla, zona_sigla, resultado_sigla)
        
        # Objeto serializável como dicionário 
        dicionario_serializavel = jogada_obj.para_dicionario()
        
        print(f"> Servidor recebeu: '{string_jogada}' e retornou: {jogada_obj.__repr__()}")
        return dicionario_serializavel
        
    except Exception as e:
        # Tratamento de erros
        print(f"Erro no processamento: {e}")
        raise Exception(f"Erro ao processar a jogada - {e}")
    
# Configuração do servidor RPC
servidor = SimpleXMLRPCServer((IP, PORTA))
print(f"Servidor iniciado e ouvindo a porta {PORTA}.")
# Registra a função
servidor.register_function(parser_string_jogada, "processar_jogada_padel")
# Mantém o servidor rodando
servidor.serve_forever()

