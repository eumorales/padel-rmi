import xmlrpc.client
from jogada import Jogada 

IP = "localhost"
PORTA = 8000
LINK = f"http://{IP}:{PORTA}"

# Strings de teste
string = [
    "sm;z1;p", # ("Smash","Zona1","Ponto")
    "vo;z2;e", # ("Voleio","Zona2","Erro")
    "ba;z3;p", # ("Bandeja","Zona3","Ponto")
    "vo;z4;p"  # ERRO: 'z4' é uma zona inválida
]

def processar_jogada(proxy, string_entrada):
    try:
        # Chama a função remota 
        dicionario_jogada = proxy.processar_jogada_padel(string_entrada)
        
        # Separa por variáveis
        nome = dicionario_jogada['nomeFundamento']
        zona = dicionario_jogada['zona']
        resultado = dicionario_jogada['resultado']

        print(f"-> Jogada(\"{nome}\", \"{zona}\", \"{resultado}\")\n")

    except xmlrpc.client.Fault as fault:
        # Tratamento de erros retornados pelo servidor
        print(f"-> ERRO RPC: {fault.faultString}\n")
    except Exception as e:
        # Captura outros erros 
        print(f"-> ERRO: {e}\n")


try:
    servidor = xmlrpc.client.ServerProxy(LINK)
    
    print(f"Cliente conectado a {LINK}.")

    print("\nRodando string de teste:\n")
    for string_entrada in string:
        print(f"[{string_entrada}]")
        processar_jogada(servidor, string_entrada)

    print("\nInforme a jogada (ex: vo;z1;p).\n")
    
    while True:
        input_usuario = input("> ")
        
        # Remove espaços em branco
        string_entrada = input_usuario.strip()
        
        if not string_entrada:
            continue # Ignora se o usuário apertar Enter
            
        print(f"[{string_entrada}]")
        processar_jogada(servidor, string_entrada)
        
except ConnectionRefusedError:
    print(f"\nConexão recusada.")
except KeyboardInterrupt:
    print("\n\nEncerrando o cliente...")
except Exception as e:
    print(f"\nErro: {e}")