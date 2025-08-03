# 🖥️ Sistema de Monitoramento de Sistema

Um script inteligente que monitora a saúde do seu sistema Linux, analisando temperatura da CPU/GPU e processos que mais consomem memória, com notificações desktop em tempo real.

## 🚀 Funcionalidades

- **🌡️ Monitoramento de Temperatura**: Acompanha CPU e GPU em tempo real
- **💾 Análise de Processos**: Identifica os 5 processos que mais consomem memória
- **🔔 Notificações Inteligentes**: Alertas desktop com diferentes níveis de urgência
- **🤖 Análise por IA**: Usa Google Gemini para análise inteligente dos dados
- **⚡ Critérios Precisos**: Sistema de classificação automática (OK/Atenção/Crítica)

## 📋 Pré-requisitos

### Sistema
- Linux (testado em distribuições baseadas em Ubuntu/Debian)
- Python 3.8+
- `sensors` (lm-sensors)
- `notify-send` (libnotify-bin)

### Instalação de Dependências do Sistema
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install lm-sensors libnotify-bin

# Configurar sensores (executar apenas uma vez)
sudo sensors-detect
```

### Python
- UV package manager
- Google API Key (Gemini)

## 🛠️ Instalação

1. **Clone/Baixe o projeto**
```bash
git clone <seu-repo>
cd temperature_analysis
```

2. **Configure o ambiente Python**
```bash
# O projeto usa UV para gerenciamento de dependências
uv sync
```

3. **Configure a API Key do Google**
```bash
# Crie um arquivo .env na raiz do projeto
echo "GOOGLE_API_KEY=sua_chave_aqui" > .env
```

### Como obter a Google API Key:
1. Acesse [Google AI Studio](https://aistudio.google.com/)
2. Crie uma nova API Key
3. Copie e cole no arquivo `.env`

## 🏃‍♂️ Como Usar

### Execução Manual
```bash
# Executar uma vez
uv run main.py
```

### Execução Automática (Recomendado)
Para monitoramento contínuo, configure um cron job:

```bash
# Editar crontab
crontab -e

# Adicionar linha para executar a cada 10 minutos
*/10 * * * * cd /home/seu_usuario/caminho/do/projeto && /usr/bin/uv run main.py

# Ou a cada 30 minutos
*/30 * * * * cd /home/seu_usuario/caminho/do/projeto && /usr/bin/uv run main.py
```

## 📊 Como Funciona

### Critérios de Temperatura
- **🟢 OK**: CPU ≤ 65°C E GPU ≤ 70°C
- **🟡 Atenção**: CPU entre 66-80°C OU GPU entre 71-85°C  
- **🔴 Crítica**: CPU > 80°C OU GPU > 85°C

### Formato da Notificação
```
🌡️ Temperatura: OK (CPU: 45.2°C, GPU: 38.0°C) | 💾 Top 5: brave 12.1%, code 8.3%, docker 5.2%, firefox 4.1%, gnome-shell 3.8%
```

### Dados Coletados
- **Temperatura**: Via comando `sensors`
- **Processos**: Via comando `ps` ordenado por uso de memória
- **Análise**: IA processa e formata os dados de forma inteligente

## ⚙️ Configuração

### Personalizar Intervalo da Notificação
Edite o arquivo `main.py`, linha com `'-t', '15000'`:
```python
'-t', '15000',  # 15 segundos (15000ms)
'-t', '30000',  # 30 segundos
'-t', '60000',  # 1 minuto
```

### Personalizar Urgência da Notificação
```python
'-u', 'normal'   # Normal (padrão)
'-u', 'low'      # Baixa prioridade
'-u', 'critical' # Alta prioridade (para temperaturas críticas)
```

## 🗂️ Estrutura do Projeto
```
temperature_analysis/
├── main.py          # Script principal
├── README.md        # Este arquivo
├── .env            # Variáveis de ambiente (criar)
├── pyproject.toml  # Configurações do projeto
└── uv.lock        # Lock file das dependências
```

## 🐛 Solução de Problemas

### Erro: "sensors: command not found"
```bash
sudo apt install lm-sensors
sudo sensors-detect
```

### Erro: "notify-send: command not found"
```bash
sudo apt install libnotify-bin
```

### Notificações não aparecem
- Verifique se está em um ambiente desktop (GNOME, KDE, etc.)
- Teste manualmente: `notify-send "Teste" "Funcionando"`

### Erro de API Key
- Verifique se o arquivo `.env` existe
- Confirme se a chave está correta
- Teste a chave no Google AI Studio

## 🔧 Desenvolvimento

### Dependências Principais
- `langchain-google-genai`: Integração com Google Gemini
- `langchain-core`: Funcionalidades base do LangChain
- `python-dotenv`: Carregamento de variáveis de ambiente

### Modificar o Prompt
Edite a variável `template` em `main.py` para personalizar a análise da IA.

## 📝 Logs e Debug

Para debug, descomente as linhas de print no `main.py`:
```python
print(f"Temperature: {temperature.stdout.strip()}")
print(f"Processes:\n{process.stdout.strip()}")
print(f"Context:\n{context}")
```
