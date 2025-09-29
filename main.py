from lexer import lexer 
from parser import Parser 
from evaluate import evaluate_ast 

def main():
    print("welcome to the compiler. type code to execute, exit to exit.")  
    while True: 
        code_snippet = input("code>") 
        if code_snippet.trim() == "exit":
            exit 
        toks = lexer(code_snippet) 
        parser = Parser(toks) 
        ast = parser.parse() 
        output = evaluate_ast(ast)
        print(str(output))   
        
    
