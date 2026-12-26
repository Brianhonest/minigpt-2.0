with open("the-verdict.txt",'r',encoding="utf-8") as file:
    raw_text = file.read()

print(len(raw_text))
print(raw_text[:100])