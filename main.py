import random
import time

def counting_sort_animated(input_array: list[int], array_index: int) -> tuple[list[int], float]:
    if not input_array:
        return [], 0.0

    algo_time_seconds = 0.0

    # Isolamento do tempo: mede apenas as operações do algoritmo, ignorando prints e sleeps
    t0 = time.perf_counter()
    minimum_value = min(input_array)
    maximum_value = max(input_array)
    value_range = maximum_value - minimum_value + 1

    if value_range > 10**7:
        raise ValueError("Range de valores excessivo. Risco de Out of Memory.")

    frequency_array = [0] * value_range
    sorted_output_array = [0] * len(input_array)
    algo_time_seconds += (time.perf_counter() - t0)

    delay = 1.5 # Animação mais lenta para visualização

    def print_frame(title: str) -> None:
        # Uso de códigos ANSI para contraste: Ciano(Título), Amarelo(Frequência), Verde(Saída)
        print(f"\n\033[1;36m--- {title} ---\033[0m")
        print(f"Original:   {input_array}")
        print(f"Frequência: \033[1;33m{frequency_array}\033[0m")
        print(f"Saída:      \033[1;32m{sorted_output_array}\033[0m")
        time.sleep(delay)

    print(f"\n\033[1;35mIniciando animação do Array {array_index}...\033[0m")
    print_frame("Estado Inicial")

    for number in input_array:
        t0 = time.perf_counter()
        normalized_index = number - minimum_value
        frequency_array[normalized_index] += 1
        algo_time_seconds += (time.perf_counter() - t0)
        
        print_frame(f"Contando elemento: {number}")

    t0 = time.perf_counter()
    for index in range(1, len(frequency_array)):
        frequency_array[index] += frequency_array[index - 1]
    algo_time_seconds += (time.perf_counter() - t0)
    
    print_frame("Acumulando Frequências (Calculando posições)")

    for index in range(len(input_array) - 1, -1, -1):
        t0 = time.perf_counter()
        current_number = input_array[index]
        normalized_index = current_number - minimum_value
        
        position_in_output = frequency_array[normalized_index] - 1
        sorted_output_array[position_in_output] = current_number
        frequency_array[normalized_index] -= 1
        algo_time_seconds += (time.perf_counter() - t0)
        
        print_frame(f"Alocando elemento: {current_number}")

    print_frame("Ordenação Concluída")
    
    return sorted_output_array, algo_time_seconds * 1000


def main() -> None:
    try:
        number_of_arrays = int(input("Informe a quantidade de arrays: "))
        global_array_size = int(input("Informe o tamanho global dos arrays: "))

        if number_of_arrays < 1 or global_array_size < 0:
            print("Valores inválidos. A quantidade deve ser >= 1 e o tamanho >= 0.")
            return
    except ValueError:
        print("Erro: Entrada não é um número inteiro válido.")
        return

    total_execution_time_ms = 0.0
    successful_operations = 0

    for index in range(number_of_arrays):
        # Range reduzido para [-15, 15] para evitar que o frequency_array quebre o layout do terminal
        input_array = [random.randint(-15, 15) for _ in range(global_array_size)]
        
        try:
            sorted_array, elapsed_time_ms = counting_sort_animated(input_array, index + 1)
            
            total_execution_time_ms += elapsed_time_ms
            successful_operations += 1
            
            print(f"\n\033[1;37mArray {index + 1} original: {input_array}\033[0m")
            print(f"\033[1;37mArray {index + 1} ordenado: {sorted_array}\033[0m")
            print(f"\033[1;31mTempo de execução (apenas algoritmo): {elapsed_time_ms:.4f} ms\033[0m\n")
            
            time.sleep(2) # Pausa extra antes de transitar para o próximo array
            
        except ValueError as exception:
            print(f"\nErro no Array {index + 1}: {exception}")

    if successful_operations > 0:
        average_execution_time = total_execution_time_ms / successful_operations
        print(f"\033[1;34mTempo médio de execução: {average_execution_time:.4f} ms\033[0m")

if __name__ == "__main__":
    main()