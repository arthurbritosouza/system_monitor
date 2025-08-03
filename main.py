from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
import subprocess
import os

load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    temperature=0.0,
    max_output_tokens=1000,
)
data = """
Temperature using sensors: {temperature}
Processes:
{process}
    """


temperature  = subprocess.run(["sensors"], capture_output=True, text=True)
# print(f"Temperature: {temperature.stdout.strip()}")
process = subprocess.run(
    "ps -eo pid,user,%mem,%cpu,cmd --sort=-%mem | head -n 31",
    shell=True,
    capture_output=True,
    text=True
)

# print(f"Processes:\n{process.stdout.strip()}")

context = data.format(
    temperature=temperature.stdout.strip(),
    process=process.stdout.strip()
)

# print(f"Context:\n{context}")


template = PromptTemplate(
    input_variables=["context"],
    template="""Analise a temperatura da CPU e GPU e os 30 processos que mais consomem memória na máquina.  

Responda EXATAMENTE neste formato, em uma única linha contínua sem quebras:

🌡️ Temperatura: [STATUS] (CPU: [X]°C, GPU: [Y]°C) | 💾 Top 5: [processo1 %], [processo2 %], [processo3 %], [processo4 %], [processo5 %]

Exemplo:
🌡️ Temperatura: OK (CPU: 41.5°C, GPU: 33.0°C) | 💾 Top 5: brave 9.8%, code 6.1%, obsidian 4.4%, jenkins 3.0%, gnome-shell 2.9%

%% Critérios de temperatura obrigatórios %%
- OK: CPU ≤ 65°C E GPU ≤ 70°C
- Atenção: CPU entre 66-80°C OU GPU entre 71-85°C  
- Crítica: CPU > 80°C OU GPU > 85°C
%% Fim dos critérios %%

%% Instruções importantes %%
- Use apenas UMA LINHA de texto corrido
- Não use quebras de linha ou formatação em bloco
- Para os processos, inclua apenas: nome + porcentagem de RAM
- Se processos repetidos, use apenas o que consome mais memória
- Extraia apenas o nome principal do executável (sem caminho completo)
- SIGA RIGOROSAMENTE os critérios de temperatura acima
%% Fim das Instruções %%

Contexto:  
{context}
""",
)

chain = template | llm | StrOutputParser()

response = chain.invoke(context)
print(response)

# Notificação melhorada com ícone e formatação
subprocess.run([
    'notify-send', 
    'Sistema - Monitoramento',  # Título mais descritivo
    response, 
    '-t', '15000',  # 15 segundos (mais razoável)
    '-i', 'utilities-system-monitor',  # Ícone do monitor do sistema
    '-u', 'normal'  # Urgência normal
])

