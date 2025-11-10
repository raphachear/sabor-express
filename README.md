# 🍽️ Sabor Express

## 🧩 Descrição do Problema

O projeto **Sabor Express** tem como objetivo melhorar o processo de **entregas de pedidos** de um restaurante.  
A ideia é encontrar **as melhores rotas de entrega** e **agrupar pedidos próximos**, ajudando a reduzir o tempo e o custo de transporte.

---

## 🎯 Objetivos

- Modelar o mapa de entregas como um **grafo**;  
- Usar algoritmos de **busca e agrupamento** para otimizar as rotas;  
- Gerar imagens com o **grafo e os grupos de entregas**;  
- Analisar o desempenho e possíveis melhorias do modelo.

---

## 🧠 Abordagem

1. Leitura dos dados dos arquivos `.csv` (locais e entregas);  
2. Criação do grafo com as conexões entre os pontos;  
3. Uso do algoritmo **A\*** para buscar o melhor caminho entre dois locais;  
4. Aplicação do **K-Means** para agrupar entregas próximas;  
5. Geração de uma imagem mostrando o grafo e os resultados.

---

## ⚙️ Algoritmos Utilizados

| Algoritmo | Finalidade |
|------------|-------------|
| **A\*** | Busca o caminho mais curto entre dois pontos no grafo |
| **K-Means** | Agrupa locais de entrega próximos entre si |

---

## 🗺️ Diagrama do Grafo

O grafo foi gerado automaticamente pelo código e salvo em:


Exemplo:

![Grafo de Entregas](outputs/grafo.png)

---

## 📊 Resultados e Análise

- O algoritmo **A\*** encontrou boas rotas com baixo custo;  
- O **K-Means** formou grupos coerentes de entregas próximas;  
- O código rodou bem com dados de tamanho médio.

**Limitações:**
- O A\* depende da heurística usada, podendo não ser ótimo em todos os casos;  
- O K-Means precisa de um número de grupos definido manualmente.

**Melhorias Futuras:**
- Testar outros algoritmos de busca (como Dijkstra);  
- Usar técnicas mais avançadas de otimização de rotas;  
- Criar uma interface para o usuário inserir pontos de entrega.

---

## 💻 Tecnologias Usadas

- Python  
- NetworkX  
- Pandas  
- Matplotlib  
- Scikit-learn  

---

## 📁 Estrutura do Projeto

```
sabor-express/
│
├── data/
│   ├── entregas.csv
│   └── mapa.csv
│
├── outputs/
│   └── grafo.png
│
├── src/
│   ├── grafo.py
│   ├── kmeans.py
│   ├── main.py
│   └── __pycache__/
│
├── requirements.txt
└── README.md
```

## 🏁 Conclusão

O projeto **Sabor Express** mostra como é possível usar **grafos e agrupamento de dados** para resolver problemas de **entregas e rotas**.  
Mesmo sendo um modelo simples, ele já ajuda a entender como funciona a otimização de caminhos e pode ser melhorado no futuro.

---

✏️ *Desenvolvido por Raphaela Chear Tiberio*
