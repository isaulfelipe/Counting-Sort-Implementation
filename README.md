# Counting Sort em Python

Implementação estável e segura do algoritmo de ordenação não comparativo Counting Sort.

## Complexidade
* **Tempo:** $O(n+k)$ onde $n$ é o número de elementos e $k$ é a amplitude do intervalo.
* **Espaço:** $O(k)$ para o array auxiliar de frequências.
* **Estabilidade:** Sim (mantida através da iteração reversa na reconstrução do array).

## Características da Implementação
* **Suporte a números negativos:** Utilização de deslocamento dinâmico (`minimum_value` como offset).
* **Segurança de memória:** Verificação preventiva contra estouro de memória (Out of Memory - OOM) caso a amplitude $k$ exceda $10^7$.
* **Código Limpo:** Nomes de variáveis descritivos e tipagem estática explicada.

## Execução
```bash
git clone https://github.com/isaulfelipe/Counting-Sort-Implementation.git

cd Counting-Sort-Implementation

python counting_sort.py
```