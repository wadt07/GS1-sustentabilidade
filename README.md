# GS - Solucoes em Energias Renovaveis e Sustentaveis

Sistema de monitoramento inteligente para missao espacial experimental, desenvolvido para a Global Solution 2025 da FIAP.

## Integrantes

- Guilherme Wadt de Oliveira — RM 569375
- Gustavo Naville Tobara — RM 570674
- Pedro Henrique Silva Santos — RM 571537

## Sobre o Projeto

O sistema monitora dados simulados de uma missao espacial focando em energias renovaveis e sustentabilidade. Ele le os dados de telemetria, calcula o balanco energetico da missao, gera alertas automaticos quando algo esta fora do normal e recomenda acoes para cada situacao.

## O que o sistema faz

- Gera dados simulados de temperatura, bateria, energia solar, comunicacao e modulos da nave
- Calcula energia gerada pelos paineis solares x energia consumida (potencia x tempo)
- Mostra se a missao esta em deficit ou superavit energetico
- Gera alertas automaticos de acordo com os niveis criticos
- Recomenda acoes automaticas dependendo do que foi detectado
- Roda em ciclos de monitoramento continuo

## Como rodar

So precisar ter Python 3 instalado, nao tem nenhuma biblioteca externa.

```bash
python missao_espacial.py
```

O programa vai rodar 3 ciclos de leitura mostrando o painel completo de cada um.

## Estrutura do Codigo

```
missao_espacial.py
├── gerar_dados_missao()      # simula os dados de telemetria
├── calcular_energia()        # calcula balanco energetico (P x t)
├── gerar_alertas()           # verifica limites e gera alertas
├── tomar_decisao()           # decide nivel de risco e acoes
├── exibir_painel()           # mostra tudo no terminal
└── monitoramento_continuo()  # loop principal
```

## Regras de Alerta

| Parametro | Atencao | Critico |
|---|---|---|
| Temperatura | > 65C | > 80C |
| Bateria | < 40% | < 20% |
| Captacao Solar | < 30% | - |
| Velocidade orbital | - | < 7.0 km/s |
| Comunicacao | Instavel | Falha |
| Balanco energetico | Deficit | - |

## Tecnologias

- Python 3
- Biblioteca `random` (simulacao de dados)
- Biblioteca `time` (intervalo entre ciclos)

## Video

Link do video: https://youtube.com/shorts/b08StzuKCD0?si=CdSwUAWKTD6CFO4N
