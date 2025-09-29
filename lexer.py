# lexer.py  

import re 
from collections import namedtuple 

Token = namedtuple("Token", ["type", "value"])  

def lexer(text): 
    token_spec = [
        ("NUMBER", r"\d+"), 
        ("PLUS", r"\+"), 
        ("MINUS", r"-"), 
        ("MUL", r"\*"), 
        ("DIV", r"/"), 
        ("LPAREN", r"\("), 
        ("RPAREN", r"\)"), 
        ("SKIP", r"[ \t]+") # spaces  
    ] 

    regex = "|".join(f"(?P<{name}>{pattern})" for name, pattern in token_spec) 
    for m in re.finditer(regex, text):
        kind = m.lastgroup
        value = m.group()
        if kind == "NUMBER": 
            value = int(value) 

        if kind != "SKIP": 
            yield Token(kind, value)      


if __name__ == "__main__": 
    snippet = "3 + 4 * (2-1)"
    print(snippet) 
    print(list(lexer(snippet)))  
