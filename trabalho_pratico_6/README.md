# Trabalho Pratico 06 - Algoritmo Genetico

GCC 128 - Inteligencia Artificial

**Integrantes:** Anderson Fernandes Barbosa e Joao Pedro Brites

## Instalacao

Python 3.10 ou superior com `matplotlib` e `reportlab`.

```bash
python3 -m pip install matplotlib reportlab
```

## Execucao

No terminal, dentro desta pasta:

```bash
python3 genetic_algorithm.py --runs 20 --generations 150 --seed 42
python3 -m unittest -v
```

O script gera `evolucao_representativa.png`,
`analise_sensibilidade.png`, `resultados_sensibilidade.csv` e
`resultados.json`.

## Arquivos

- `genetic_algorithm.py`: implementacao completa do AG e experimentos.
- `test_genetic_algorithm.py`: testes da funcao, fitness, limites e convergencia.
- `anderson_fernandes-joao_pedro_algoritmo_genetico.ipynb`: notebook didatico.
- `anderson_fernandes-joao_pedro_relatorio_tp06.pdf`: relatorio tecnico.
- `ROTEIRO_APRESENTACAO.md`: roteiro para gravacao de um video de ate 7 minutos.
- `LINK_VIDEO.txt`: local reservado para o link nao listado/compartilhado do video.
