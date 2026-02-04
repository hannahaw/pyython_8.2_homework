def is_palindrome(text):
    clean_text = ""
    for char in text:
        if char.isalnum():
            clean_text = clean_text + char.lower()
            
    reversed_text = clean_text[::-1]
    
    if clean_text == reversed_text:
        return True
    else:
        return False

if __name__ == "__main__":
    assert is_palindrome('A man, a plan, a canal: Panama') == True, 'Test1'
    assert is_palindrome('0P') == False, 'Test2'
    assert is_palindrome('a.') == True, 'Test3'
    assert is_palindrome('aurora') == False, 'Test4'
    print("ОК")
