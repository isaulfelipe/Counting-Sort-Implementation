import random
import time

def counting_sort(input_array: list[int]) -> list[int]:
    if not input_array:
        return []

    minimum_value = min(input_array)
    maximum_value = max(input_array)
    value_range = maximum_value - minimum_value + 1

    if value_range > 10**7:
        raise ValueError("Range de valores excessivo. Risco de Out of Memory.")

    frequency_array = [0] * value_range
    sorted_output_array = [0] * len(input_array)

    for number in input_array:
        normalized_index = number - minimum_value
        frequency_array[normalized_index] += 1

    for index in range(1, len(frequency_array)):
        frequency_array[index] += frequency_array[index - 1]

    for index in range(len(input_array) - 1, -1, -1):
        current_number = input_array[index]
        normalized_index = current_number - minimum_value
        
        position_in_output = frequency_array[normalized_index] - 1
        sorted_output_array[position_in_output] = current_number
        
        frequency_array[normalized_index] -= 1

    return sorted_output_array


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

    total_execution_time_milliseconds = 0.0
    successful_sort_operations = 0

    for index in range(number_of_arrays):
        input_array = [random.randint(-1000, 1000) for _ in range(global_array_size)]
        
        try:
            start_time = time.perf_counter()
            sorted_array = counting_sort(input_array)
            end_time = time.perf_counter()
            
            elapsed_time_milliseconds = (end_time - start_time) * 1000
            total_execution_time_milliseconds += elapsed_time_milliseconds
            successful_sort_operations += 1
            
            print(f"\nArray {index + 1} original: {input_array}")
            print(f"Array {index + 1} ordenado: {sorted_array}")
            print(f"Tempo de execução: {elapsed_time_milliseconds:.4f} ms")
        except ValueError as exception:
            print(f"\nErro no Array {index + 1}: {exception}")

    if successful_sort_operations > 0:
        average_execution_time = total_execution_time_milliseconds / successful_sort_operations
        print(f"\nTempo médio de execução: {average_execution_time:.4f} ms")

if __name__ == "__main__":
    main()