import sys
from stats import get_word_count,get_char_count,sorted_dict

def get_books_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()





def main():
    print("============ BOOKBOT ============")
    print("Usage: python3 main.py <path_to_book>")
    print(f"Analyzing book found at {sys.argv[1]}")
    print("----------- Word Count ----------")

    text = get_books_text(sys.argv[1])

    print(f"Found {get_word_count(text)} total words")

    print("--------- Character Count -------")
    char_count = get_char_count(text) #dictionary of character appearance with their count 

    sorted_list = sorted_dict(char_count)
    for dict_item in sorted_list:
        if dict_item["char"].isalpha():
            print(f'{dict_item["char"]}: {dict_item["num"]}')
    print("============= END ===============")


main()

