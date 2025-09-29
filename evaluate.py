# evaluate.py 
# evalutes the AST tree

def eval_ast(node):
    kind = node[0] 
    if kind == "num":
        return node[1]
    elif kind == "binop":
        _, op, left, right = node 
        lval, rval = eval_ast(left), eval_ast(right) 
        if op == "PLUS": return lval + rval
        if op == "MINUS": return lval - rval
        if op == "MUL": return lval * rval 
        if op == "DIV": return lval / rval 
    
