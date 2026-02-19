# **PortaoArea19** 🚪

## **Objetivo**
O objetivo desse programa é simples: automatizar o bloqueio (`lock`) e o desbloqueio (`unlock`) de um portão em horários específicos. 

A ideia é que, quando chegar o "horário de recolher", o sistema mande um comando pro dispositivo (tipo uma câmera ou controle de acesso da Hikvision) pra trancar tudo. E quando for horário comercial, ele libera o acesso normal de novo.

---

## **Como funciona a lógica?**
O script olha que horas são agora e decide o que fazer:
- **Das 19:00 até as 07:00:** É o horário de bloqueio. O portão fica trancado.
- **Fora desse horário:** O acesso é liberado (horário comercial).

Ele usa a API **ISAPI** pra mandar esses comandos direto pro IP do aparelho.

---

## **O que você vai precisar (Bibliotecas)**
Pra rodar esse código, usei essas bibliotecas aqui:
- `requests`: Pra "conversar" com a API do dispositivo.
- `datetime`: Pra saber que horas são e controlar o tempo.
- `requests.auth`: Pra conseguir fazer o login (autenticação HTTP Digest) no aparelho.

**Pra instalar o que falta, é só rodar:**

pip install requests


---

O programa vai te avisar no console se o comando foi enviado com sucesso ou se deu algum erro de conexão (tipo se o aparelho estiver offline).

---

### **Anotações importantes:**
- O comando `2` geralmente é pra fechar (`Closed/Lock`).
- O comando `0` geralmente é o modo normal (`Normal/Unlock`).
- Se o seu aparelho for de outra marca ou modelo, talvez esses números mudem, aí é só ajustar no código!


