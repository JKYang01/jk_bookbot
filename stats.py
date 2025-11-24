def get_book_text(path_to_file:str):
    with open(path_to_file) as f:
        book_text = f.read()
    return book_text

def count_words(path_to_file:str):
    book_text = get_book_text(path_to_file)
    return len(book_text.split())

def list_dic(items:dict):
    dict_list = []
    for key, value in items.items():
        dict_list.append(dict({"char": key, "num": value}))
    return dict_list


def count_chars(path_to_file:str):
    book_text = get_book_text(path_to_file)
    count_result = dict()
    for char in book_text.lower():
        if char not in count_result:
           count_result[char] = book_text.count(char)
    dic_list = list_dic(count_result)
    sorted_count_result = sorted(dic_list,reverse=True, key=lambda x: x["num"])
    for item in sorted_count_result:
        if item["char"].isalpha():
            print(f"{item["char"]}: {item["num"]}")


