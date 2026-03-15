# Chatbot com IA Integrada

Este projeto consiste na criação de um **chatbot com Inteligência Artificial** utilizando **Python**, **Streamlit** e a **API da OpenAI**.

O objetivo do projeto é permitir que o usuário envie dúvidas sobre excel em uma interface de chat e receba respostas geradas por um modelo de IA.

A aplicação funciona como um pequeno sistema web onde o usuário pode conversar com uma IA diretamente pelo navegador.

---

# Contexto do Projeto

Este projeto foi desenvolvido **durante uma aula prática sobre criação de chatbots com Inteligência Artificial em Python**.

Durante o desenvolvimento, optei por manter no código **comentários e anotações feitas ao longo da aula**, registrando cada etapa do raciocínio e do funcionamento do sistema.

Essas anotações foram mantidas intencionalmente para que recrutadores e pessoas interessadas possam acompanhar:

- como foi estruturado o funcionamento do chatbot
- o processo de integração com a API da OpenAI
- meu processo de aprendizagem durante o estudo de IA aplicada

---

# Como o Sistema Funciona

O chatbot funciona seguindo as seguintes etapas:

1. O usuário digita uma mensagem no campo de chat.
2. A mensagem do usuário é exibida na interface.
3. A pergunta é enviada para um modelo de IA da OpenAI.
4. A IA processa a mensagem e gera uma resposta.
5. A resposta da IA é exibida no chat.
6. O histórico da conversa é armazenado para manter o contexto da conversa.

---

# Tecnologias Utilizadas

- Python
- Streamlit
- OpenAI API

O **Streamlit** foi utilizado para criar a interface web de forma simples, permitindo desenvolver **front-end e back-end utilizando apenas Python**.

---

# Estrutura do Chat

O sistema mantém um histórico de mensagens utilizando: st.session_state

Isso permite armazenar a conversa durante a sessão do usuário, garantindo que a IA receba o **contexto completo da conversa**.

Cada mensagem é armazenada no formato:

{
"role": "user ou assistant",
"content": "texto da mensagem"
}

---

# Funcionamento da Interface

A interface foi construída com **Streamlit**, utilizando componentes como:

- `st.chat_input()` → campo onde o usuário digita a mensagem  
- `st.chat_message()` → exibição das mensagens no chat  
- `st.session_state` → armazenamento do histórico da conversa  

O Streamlit permite criar aplicações web rapidamente e também possui **layout responsivo**, funcionando em diferentes tamanhos de tela.

---

# Como Executar o Projeto

Primeiro instale as dependências necessárias: pip install streamlit openai
Depois execute o projeto no terminal com: streamlit run chatbot_ia_streamlit.py

Após executar o comando, o Streamlit abrirá automaticamente uma página no navegador com o chatbot.

---

# Estrutura do Projeto

Após executar o comando, o Streamlit abrirá automaticamente uma página no navegador com o chatbot.

---
chatbot-ia-streamlit
│
├── chatbot.py
├── README.md
└── requirements.txt

---

# Objetivo do Projeto

Este projeto foi desenvolvido com o objetivo de praticar:

- criação de aplicações web com Python
- integração com APIs de Inteligência Artificial
- desenvolvimento de chatbots
- uso do Streamlit para criação de interfaces interativas

