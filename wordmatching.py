def match_words(words) :
    ctr = 0 
    lst = []
    for word in words :
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1 
            lst.append(word)
    print("List Of Words With First And Last Character Same\n",lst)  
    return ctr
count = match_words(['abc' , 'cfc' , 'xyz' , 'aba' , '1221'])     
print("Number Of Words Having First And Last Character Same : " , count) 