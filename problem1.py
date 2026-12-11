def count_vowels_and_consonants(text: str) -> dict:
    vowels = "aeiou"
    unli = 0
    undosh = 0
    for i in text.lower():     
        if i.isalpha():         
            if i in vowels:
                unli += 1
            else:
                undosh += 1
    return {"unli": unli, "undosh": undosh}