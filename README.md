# Counting Sort em Python

Implementação estável e segura do algoritmo de ordenação não comparativo Counting Sort, com suporte a múltiplos casos de teste gerados dinamicamente.

## Complexidade
* **Tempo:** $O(n+k)$ onde $n$ é o número de elementos e $k$ é a amplitude do intervalo.
* **Espaço:** $O(k)$ para o array auxiliar de frequências.
* **Estabilidade:** Sim (mantida através da iteração reversa na reconstrução do array).

## Características da Implementação
* **Interatividade:** O usuário define a quantidade de arrays e o tamanho global das estruturas via terminal.
* **Geração Aleatória:** Os arrays são preenchidos automaticamente com inteiros pseudoaleatórios no intervalo de -1000 a 1000.
* **Suporte a números negativos:** Utilização de deslocamento dinâmico (`minimum_value` como offset) para indexação correta.
* **Segurança de memória:** Verificação preventiva contra estouro de memória (Out of Memory - OOM) caso a amplitude $k$ exceda $10^7$.
* **Código Limpo:** Variáveis com nomenclaturas descritivas, tipagem estática e tratamento de exceções robusto para entradas inválidas.

## Execução
```bash
git clone https://github.com/isaulfelipe/Counting-Sort-Implementation.git

cd Counting-Sort-Implementation

python main.py