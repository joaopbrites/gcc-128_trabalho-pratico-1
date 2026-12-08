**GCC 128 \- Inteligência Artificial**

**Ahmed Ali Abdalla Esmin**

# Trabalho Prático 06 \- Algoritmo Genético

# 1\. Objetivo

Implementar um Algoritmo Genético (AG) para a otimização de uma função matemática, aplicando os operadores evolutivos (seleção, cruzamento e mutação) para buscar o ponto de mínimo (ou máximo) global. O objetivo é compreender, na prática, a modelagem computacional e o comportamento de convergência de cada etapa de um AG.

## 2\. Atividade Proposta

Modelar e resolver um problema de otimização contínua por meio de um Algoritmo Genético. Você deverá utilizar a função de referência definida abaixo (ou outra função matemática previamente acordada com o professor), definir a forma de codificação dos indivíduos e configurar os parâmetros do algoritmo, acompanhando a evolução da população ao longo das gerações.

### Função de Referência (Estudo de Caso)

Encontrar o **ponto de mínimo global** da seguinte função quadrática:

$$f(x)={x}^{2}-3x+4$$

* **Domínio (espaço de busca):** $x\in [-10,20]$  
* **Referência Analítica (Gabarito Matemático):** O ponto de mínimo exato ocorre em $x=1,5$, onde $f(1,5)=1,75$. *(Este valor deve ser usado na etapa de análise para validar a precisão do seu algoritmo).*

## 3\. Requisitos Técnicos da Aplicação

A aplicação desenvolvida deve contemplar obrigatoriamente os seguintes itens:

* **Codificação dos Indivíduos:** Representação binária (com mapeamento/decodificação para o intervalo $[-10,20]$) ou codificação real (ponto flutuante respeitando os limites do domínio).  
* **População Inicial:** Gerada de forma aleatória e uniforme dentro do espaço de busca.  
* **Função de Aptidão (*Fitness*):** Coerente com o objetivo de minimização (lembrando que em AGs, indivíduos com menor valor de $f(x)$ devem possuir maior aptidão).  
* **Operadores Genéticos:**  
  * **Seleção:** Ex. Torneio ou Roleta.  
  * **Cruzamento (*Crossover*):** Ex. Ponto único, dois pontos (para binário) ou média aritmética/BLX\-$\alpha$ (para real).  
  * **Mutação:** Ex. Inversão de bit (*bit-flip*) ou perturbação gaussiana/uniforme.  
  * *(Opcional recomendado)* **Elitismo:** Preservação do melhor indivíduo de uma geração para a próxima.  
* **Critério de Parada:** Número máximo de gerações e/ou estagnação da melhor aptidão (convergência).  
* **Visualização da Evolução:** Exibição da evolução da melhor aptidão e da aptidão média da população ao longo das gerações (por meio de gráfico de linha ou tabela resumo).

## 4\. Análise Experimental e Discussão (Relatório)

Para enriquecer a análise e evitar que o experimento se limite a uma única execução trivial, o relatório deve conter:

1. **Modelagem:** Explicação da codificação escolhida, da fórmula de *fitness* e dos operadores implementados.  
2. **Parâmetros Utilizados:** Tabela contendo tamanho da população, número de gerações, taxa de cruzamento (${p}_{c}$), taxa de mutação (${p}_{m}$) e tamanho do torneio/elitismo.  
3. **Análise de Sensibilidade (Comparação de Cenários):** Execute o algoritmo variando pelo menos um parâmetro crítico (ex.: *Cenário A com mutação baixa de 1%* vs. *Cenário B com mutação alta de 20%*, ou *população pequena vs. população grande*) e discuta como isso afetou a velocidade de convergência e a precisão em relação ao mínimo real ($x=1,5$).  
4. **Resultados e Conclusões:** Gráficos/tabelas de evolução e considerações finais sobre o desempenho do AG.

## 5\. Critérios de Avaliação

* Implementação correta e funcional de todas as etapas do AG (codificação, seleção, cruzamento, mutação e parada).  
* Coerência matemática da função de aptidão com o problema de minimização.  
* Clareza na apresentação da evolução da aptidão ao longo das gerações.  
* Qualidade, organização e profundidade da análise no relatório técnico.  
* Clareza da explicação no código-fonte e no vídeo de apresentação.

## 6\. Instruções de Entrega

Entregar um único arquivo compactado no formato **`nome1_nome2.ZIP`** contendo:

1. **Código-fonte** da aplicação (`.py` ou `.ipynb`) devidamente comentado.  
2. **Relatório técnico** (`.pdf`) descrevendo a modelagem, os parâmetros, os resultados (gráficos/tabelas) e as conclusões.  
3. **Vídeo de apresentação** (máx. 5 a 7 minutos) explicando o código e os resultados obtidos *(hospedar no YouTube como "Não Listado" ou no Google Drive com acesso liberado, e inserir o link na capa/slide final do relatório)*.

> **Observação Importante:** A ausência de qualquer um dos três itens exigidos (código, relatório ou link funcional do vídeo) acarretará penalização severa ou nota zero na atividade.

> 

> 

> 

> 

> 

> 

> 

> 

> 

> 

> 

> 

> 

> 

> 

> 

> 

> 

> 

> 

