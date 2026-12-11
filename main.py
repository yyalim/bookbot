import sys

from stats import chars_dict_to_sorted_list, count_characters, get_num_words


def get_book_text(file_path: str) -> str:
    file_contents = ""
    with open(file_path) as f:
        file_contents = f.read()

    return file_contents


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")

    book = get_book_text(book_path)
    wc_book = get_num_words(book)
    cc = count_characters(book)
    sc = chars_dict_to_sorted_list(cc)

    print("----------- Word Count ----------")
    print(f"Found {wc_book} total words")

    print("--------- Character Count -------")
    for char, count in sc:
        if not char.isalpha():
            continue
        print(f"{char}: {count}")
    print("============= END ===============")


main()
