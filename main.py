from stats import get_num_words, get_num_unique_words, chars_dict_to_sorted_list
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_file_contents(book_path):
    with open(book_path, "r") as file:
        text = file.read()
    return text

def main():
    book_path = sys.argv[1]
    text = get_file_contents(book_path)
    num_word = get_num_words(text)
    chars_dict = get_num_unique_words(text)
    chars_sorted_list = chars_dict_to_sorted_list(chars_dict)
    print_report(book_path, num_word, chars_sorted_list)

def print_report(book_path, num_words, chars_sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in chars_sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")

main()