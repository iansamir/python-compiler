# parser.py 
# parses the AST tree 

class Parser:
    def __init__(self, tokens):
        self.tokens = list(tokens)
        self.pos = 0 

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None
    
    def eat(self, token_type):
        tok = self.peek() 
        if tok and tok.type == token_type:
            self.pos += 1
            return tok 
        raise SyntaxError(f"Expected {token_type}, got {tok}") 

    def parse(self):
        return self.expr() 

    def expr(self):
        node = self.term() 
        while self.peek() and self.peek().type in ("PLUS", "MINUS"):
            op = self.eat(self.peek().type)
            right = self.term() 
            node = ("binop", op.type, node, right) 
        return node  
   
    def term(self):
        node = self.factor() 
        while self.peek() and self.peek().type in ("MUL", "DIV"):
            op = self.eat(self.peek().type) 
            right = self.factor() 
            node = ("binop", op.type, node, right) 
        return node  


    def factor(self):
        
