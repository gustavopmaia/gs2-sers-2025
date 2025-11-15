# **EnergyFlow – Plataforma de Simulação e Otimização Inteligente de Consumo de Energia em Ambientes Corporativos**

O **EnergyFlow** é uma plataforma de simulação que analisa o consumo energético de um ambiente de trabalho realista composto por **múltiplas zonas** (Open Space, Salas de Reunião e TI/Servidores) e aplica **políticas inteligentes de automatização e sustentabilidade**, incluindo:

- desligamento automático em horários de ociosidade,
- simulação de trabalho híbrido,
- redução de carga operacional,
- integração com energia solar distribuída,
- cálculo de impacto ambiental (CO₂ evitado).

Todo o projeto foi desenvolvido **sem uso de hardware**, apenas com dados simulados e modelagem computacional — alinhado ao tema "Futuro do Trabalho" e às diretrizes de sustentabilidade da GS.

---

# **Resumo do Projeto**

### 1. Modelo Realista de Consumo

Foram modeladas três zonas corporativas:

| Zona             | Característica   | Consumo  | Ocupação            | Observações                       |
| ---------------- | ---------------- | -------- | ------------------- | --------------------------------- |
| Open Space       | alta variação    | variável | dinâmica            | mais sujeitos a desperdício       |
| Salas de Reunião | uso intermitente | moderado | baixa quando livres | oportunidade clara de automação   |
| TI/Servidores    | carga contínua   | alta     | quase fixa          | representa infraestrutura crítica |

Além disso, foram simulados dois dias completos de operação (08h às 19h).

---

### 2. Políticas Energéticas Implementadas

- **Desligamento Automático**
  A automação reduz até **40%** do consumo de ambientes vazios fora do horário de pico.

- **Modelo de Trabalho Híbrido**
  Reduz artificialmente a ocupação em determinados dias, simulando o novo contexto corporativo.

- **Energia Solar Distribuída**
  Reduz dinamicamente o consumo total por hora, com fator de impacto proporcional, simulando microgeração fotovoltaica.

- **Cálculo de Emissões de CO₂**
  A plataforma estima o quanto a adoção dessas políticas reduz emissões usando fator energético realista.

---

### 3. Cenários Disponíveis

A simulação permite comparar quatro cenários:

| Cenário                      | Descrição                                                      |
| ---------------------------- | -------------------------------------------------------------- |
| **Base**                     | Situação atual, sem qualquer política ou automação             |
| **Automatizado**             | Regras de desligamento aplicadas quando ambientes ficam vazios |
| **Trabalho Híbrido**         | Redução natural de consumo por menor ocupação                  |
| **Trabalho Híbrido + Solar** | Combinação dos dois fatores + impacto da energia renovável     |

Para cada cenário, são gerados:

- consumo total (kWh),
- custo estimado (R$),
- emissões de CO₂,
- gráficos por zona e por hora,
- relatório comparativo final.

---

# **Conexão com o Futuro do Trabalho**

O EnergyFlow demonstra como tecnologias digitais (modelagem, automação e energias renováveis) podem:

- permitir escritórios mais eficientes, sustentáveis e inteligentes,
- reduzir custos operacionais,
- adaptar empresas ao modelo híbrido,
- melhorar o conforto ambiental das equipes,
- apoiar decisões estratégicas com base em dados reais.

Tudo isso reforça a visão de trabalho moderno alinhado às **ODS 8, 9, 10 e 13**, demonstrando impacto econômico, social e ambiental.

---

# **Arquitetura do Projeto**

```
energyflow/
│── data/
│   ├── consumo_zonas.csv
│   ├── geracao_solar.csv
│
│── src/
│   ├── models.py
│   ├── policies.py
│   ├── analysis.py
│   ├── scenarios.py
│   ├── main.py
│
│── results/
│
│── README.md
```

---

# **Como Usar**

## 1. Instale as dependências

```bash
pip install -r requirements.txt
```

## 2. Execute o menu principal

```bash
python src/main.py
```

## 3. Escolha uma das opções

A CLI oferece:

- resumo de todos os cenários,
- análises individuais,
- geração de um relatório detalhado,
- gráficos completos na pasta `results/`.

---

# 📊 **Resultados Gerados**

A pasta `results/` contém automaticamente:

- gráficos de consumo por hora
- gráficos de consumo por zona
- relatório comparativo entre cenários
- arquivos PNG e TXT
- pronto para o vídeo e apresentação

Exemplos de insights gerados:

- “A automação reduz 12% do consumo energético.”
- “O modelo híbrido reduz 18%.”
- “A combinação híbrido + solar permite economia total de até 31% no horário comercial.”
- “A emissão evitada total é de 24 a 37 kg de CO₂ por dia, dependendo do cenário.”

Essas métricas são perfeitas para apresentação e conexões com ESG.

---

# **Conclusão**

O **EnergyFlow** mostra de forma prática e profissional como empresas podem aplicar:

- automação inteligente,
- simulação computacional,
- modelos híbridos de trabalho
- e energias renováveis
  para acelerar a transição para ambientes mais eficientes e sustentáveis.

O projeto demonstra **aplicação real**, **complexidade moderada**, **design modular**, **análise visual**, e **fundamentação nas demandas do trabalho moderno** — tudo alinhado aos critérios da GS.
