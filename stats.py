def get_num_words(text: str) -> int:
    return len(text.split())


def count_characters(text: str) -> dict[str, int]:
    count_chars = {}

    text = text.lower()

    for char in text:
        if not char in count_chars:
            count_chars[char] = 0

        count_chars[char] += 1

    return count_chars


def sort_on(char: tuple[str, int]) -> int:
    return char[1]


def chars_dict_to_sorted_list(cc: dict[str, int]) -> list[tuple[str, int]]:
    chars_tuple = []

    for key, value in cc.items():
        chars_tuple.append((key, value))

    sorted_chars = sorted(chars_tuple, key=sort_on, reverse=True)

    return sorted_chars
