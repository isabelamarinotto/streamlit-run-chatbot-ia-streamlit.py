#o que eu quero ter nesse sistema e como ele vai funcionar:
#titulo:
#input do chat: mensagem que o cliente vai digitar
#a cada msg que o usuario enviar:
    #mostrar a mensagem que o usiarui enviou no chat
    #pegar a pergunta e enviar para uma IA responder 
    #exibir a resposta da IA na tela
#frameworks (bibliotecas) que eu vou usar: 
    # streamlit pra criar o site - apenas com python criar o front end e o backend, ou seja, criar o site e a IA com python, sem precisar usar outras linguagens de programação como html, css, javascript etc
    # A IA que vamos usar: open AI 
    #pip install openai streamlit
            # *principais ferramentas pra criar sites e sistemas: Streamlit, Flask, Django, fastAPI
#no streamlit pra rodar o codigo preciso usar o terminal e digitar streamlit run e o nome do arquivo que tem que estar salvo
#streamlit é responsivo - já se adapta a tamnohs de tela ex celular etc
#streamlit pode por exemplo receber arquivos - st.file_uploader('Selecione um arquivo) - para o usuario enviar um arquivo e a IA ler 

#lista: 
    # nomedalista.append(valor) - para adicionar um valor a uma lista 
    # para pegar info da lista coloca entre colchetes o numero do indice da lista - print(nomedalista[0]) - pega o primeiro valor da lista, nomedalista[1] - pega o segundo valor da lista, etc
    #sintaxe: nomedalista = [valor1, valor2, valor3] - para criar uma lista com 3 valores, ou seja, a lista tem 3 indices - indice 0, indice 1 e indice 2
#dicionário:
    #armazena varias infos pra cada indice - idades = {'Bela' : 20, 'João' : 30} - para pegar a idade da bela - print(idades['Bela']) - vai mostrar 20, para pegar a idade do joão - print(idades['João']) - vai mostrar 30
    #sintaxe: dicionario = {chave1 : valor1, chave2 : valor2}
    #como pegar infos do dicionario: nome do dicionario ['chave']

import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# carregar variáveis do arquivo .env
load_dotenv()

# pegar chave da variável de ambiente
api_key = os.getenv("OPENAI_API_KEY")


import streamlit as st
from openai import OpenAI

# modelo_ia = OpenAI('api_key') - entrar no site da open IA e criar uma senha dizendo que é vc que ta usando
#openia api no google logar clicar na engrenagem ir no painel e criar chave
modelo_ia = OpenAI(api_key=api_key)


st.write('# Chatbot com IA') #markdown - formatação de texto do streamlit ex: # para titulo, ## para subtitulo, etc

#st.session_state - verifica nos coockies se ja existia uma lista de mansagem 
if not "lista_mensagens" in st.session_state: #se nao existe uma lista de msg no st.session_state 
    st.session_state['lista_mensagens'] = [] #ele cria um coockie com uma lista vazia

texto_usuario = st.chat_input('Digite sua mensagem ') #variavel para armazenar a mensagem do usuario

for mensagem in st.session_state['lista_mensagens']: #pra cada mensagem nova no coockie
    role = mensagem['role']
    content = mensagem['content']
    st.chat_message(role).write(content)

if texto_usuario: #se o usuario digitar algo, ou seja, se a variavel texto_usuario tiver algum valor
    st.chat_message('user').write(texto_usuario) #mostrar a mensagem do usuario no chat
    mensagem_usuario = {'role': 'user', 'content': texto_usuario} #mensagem_usuario = {'role' : user, 'content' : texto_usuario}
    st.session_state['lista_mensagens'].append(mensagem_usuario)

#ia responder:
#ja criei uma lista vazia no inicio do codigo agr eu crio a mensagem
#integrar com a openia - criar chave no comeco do codigo
    resposta_ia = modelo_ia.chat.completions.create(
    messages=st.session_state['lista_mensagens'], 
    model='gpt-4o'
    ) 
    texto_resposta_ia = resposta_ia.choices[0].message.content #pegar o primeiro item da lista que é o texto da resposta da ia
    st.chat_message('assistant').write(texto_resposta_ia)
    mensagem_ia = {'role' : 'assistant', 'content' : texto_resposta_ia}   #mensagem_ia = {'role' : assistant, 'content' : resposta_ia }
    st.session_state['lista_mensagens'].append(mensagem_ia) 


