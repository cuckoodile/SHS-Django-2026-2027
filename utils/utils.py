def normalize_name(text:str):
    # "   IaN    SuBe     " -> "Ian Sube"
    # ['IaN', 'SuBe'] split
    # "IaN SuBe"
    # "Ian Sube"    title
    

    normalized_name = " ".join(text.split()).title()

    return normalized_name


f_name = normalize_name(input("What is your first name? "))

print(f_name)