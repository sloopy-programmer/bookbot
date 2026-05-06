def get_word_count(text):
    list = text.split()
    return len(list)

def get_char_count(text):
    dict = {}
    text_lower = text.lower()
    for char in text_lower:
        if char in dict:
            dict[char] +=1 #updating
        else:
             dict[char] = 1  #setting  
    return dict

        
def sorted_dict(dict):
    list = []
    for key,value in dict.items():
        formatted_dict = {} #formatted dictionary having format -- {"char":-- , "num" : -- }
        formatted_dict["char"] = key
        formatted_dict["num"] = value

        list.append(formatted_dict)

    list.sort(reverse = True, key = sort_on)
    return list

def sort_on(items):
    return items["num"]
        

    
   