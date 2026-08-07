def find_max(a,b,c):
    if a > b:
        if a > c:
            return a 
        else:
            return c 
    if b > c:
        if a > b:
            return a 
        return b
    return c 

print(find_max(15,20,30))
print(find_max(10, 30, 4))
print(find_max(20, 1, 2))

def is_palindrome(text):
    text = text.lower()
    reveresed_text = ""

    for i in range(len(text)):
        reveresed_text += text[i]

    if reveresed_text == text:
        return True
    return False

print(is_palindrome("tacocat"))