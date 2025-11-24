

from stats import count_words,count_chars



if __name__ == '__main__':
    import sys
    if len(sys.argv)<2:
        print( 'Usage: python3 main.py <path_to_book>')
        sys.exit(1)
    path_to_file = sys.argv[1]
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_file}...")
    print("----------- Word Count ----------")
    print(f"Found {count_words(path_to_file)} total words")
    print("----------- Character Count ----------")
    count_chars(path_to_file)