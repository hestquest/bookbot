import sys
from stats import get_num_words, count_chars, sort_on, sort_for_report



def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
            
    return file_contents

#filepath = sys.argv[1]

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        filepath = sys.argv[1]
        
    text = get_book_text(filepath)
    num_words = get_num_words(text)
    char_dict = count_chars(text)
    sorted_chars = sort_for_report(char_dict)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for entry in sorted_chars:      # whatever you named the result
        ch = entry["char"]
        count = entry["num"]
        if ch.isalpha():            # skip spaces, punctuation, etc.
            print(f"{ch}: {count}")
    print("============= END ===============")

if __name__ == "__main__":
    main()

#print(sys.argv)