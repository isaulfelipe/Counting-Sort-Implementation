def counting_sort(input_array: list[int]) -> list[int]:
    if not input_array:
        return []

    minimum_value = min(input_array)
    maximum_value = max(input_array)
    value_range = maximum_value - minimum_value + 1

    # Mitigação de segurança: previne exaustão de memória (OOM)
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
    test_cases = [
        ("Array padrão", [4, 2, 2, 8, 3, 3, 1]),
        ("Array com negativos", [-5, -2, 9, 0, -1, 2, 3]),
        ("Array ordenado", [1, 2, 3, 4, 5]),
        ("Array vazio", []),
        ("Elemento único", [42])
    ]

    for description, input_array in test_cases:
        try:
            sorted_array = counting_sort(input_array)
            print(f"{description}: {sorted_array}")
        except ValueError as exception:
            print(f"Erro ({description}): {exception}")

if __name__ == "__main__":
    main()