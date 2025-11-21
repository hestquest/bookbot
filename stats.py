def get_num_words(text):
    words = text.split()
    return len(words)

def count_chars(text):
    v = 0
    lower_text = text.lower()
    char_dict = {}
    for ch in lower_text:
        if ch not in char_dict:
            char_dict[ch] = 1
        else:
            char_dict[ch] += 1
    
    return char_dict

def sort_on(items):
    return items["num"]

def sort_for_report(char_dict):
    dict_list = []
    for key, val in char_dict.items():
        indiv_dict = {}
        indiv_dict["char"] = key
        indiv_dict["num"] = val
        dict_list.append(indiv_dict)
    
    dict_list.sort(reverse=True, key=sort_on)

    return dict_list