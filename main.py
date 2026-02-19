
# Importações necessária
import datetime
import requests
from requests.auth import HTTPDigestAuth


# --- INFORMAÇÕES DE CONEXÃO E CONFIGURAÇÃO DO DISPOSITIVO ---
IP_DISPOSITIVO: str = "192.168.1.100" 
USUARIO: str = "admin"               
SENHA: str = "1234"    

# --- COMANDOS DA API ISAPI PARA CONTROLE DE PORTÃO ---
COMANDO_LIBERAR: int = 0  # Comando para liberar o acesso 
COMANDO_BLOQUEAR: int = 2 # Comando para bloquear o acesso


def controlar_portao() -> None:

    # Obtém a hora atual 
    hora_atual: datetime.time = datetime.datetime.now().time()
    
    # Define os horários de corte para bloquear entre 19:00 e 06:59:59
    inicio_bloqueio: datetime.time = datetime.time(19, 0)  # 19:00 (7 PM)
    fim_bloqueio: datetime.time = datetime.time(7, 0)      # 07:00 (7 AM)

    # Se a hora atual estiver dentro do período de bloqueioo portão é bloqueado. Caso contrário, é liberado.
    if hora_atual >= inicio_bloqueio or hora_atual < fim_bloqueio:
        print("Horário de recolher! Bloqueando portão...")
        comando_final: int = COMANDO_BLOQUEAR
    else:
        print("Horário comercial! Liberando acesso normal...")
        comando_final: int = COMANDO_LIBERAR

    # --- Configuração da requisição HTTP para a API ISAPI ---
    # A URL é construída com o IP do dispositivo e o endpoint específico para controle de porta.
    url: str = f"http://{IP_DISPOSITIVO}/ISAPI/AccessControl/RemoteControl/door/1"
    payload: str = f"<RemoteControlDoor><cmd>{comando_final}</cmd></RemoteControlDoor>"
    
    try:
        #try o joao me ensinou para tratamento de erros e logs

        response: requests.Response = requests.put(
            url,
            data=payload,
            auth=HTTPDigestAuth(USUARIO, SENHA.strip()),
            timeout=10
        )
        
        # Verifica o status da resposta HTTP
        if response.status_code == 200:
            print("Sucesso! Comando enviado ao dispositivo.")
        else:
            # Em caso de erro, exibe o código de status HTTP para depuração.
            print(f"Erro ao enviar comando ao dispositivo. Status Code: {response.status_code}")
            print(f"Resposta do dispositivo: {response.text}")

    #except agente usa para exesoes igual agente aprendeu no plsql

    except requests.exceptions.ConnectionError:
        print(f"Falha de conexão: Não foi possível conectar ao dispositivo em {IP_DISPOSITIVO}. Verifique o IP e a rede.")

    except requests.exceptions.Timeout:
        print("Falha de conexão: O tempo limite da requisição foi excedido. O dispositivo pode estar offline ou a rede lenta.")

    except requests.exceptions.RequestException as e:
        # Captura outras exceções relacionadas a requisições HTTP.
        print(f"Ocorreu um erro na requisição: {e}")

    except Exception as e:
        # Captura quaisquer outras exceções inesperadas.
        print(f"Ocorreu um erro inesperado: {e}")


# --- INICIAR ---
if __name__ == "__main__":
    controlar_portao()