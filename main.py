import ast
import math
import operator

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.Mod: operator.mod, ast.Pow: operator.pow}
FUNCS = {'sin': lambda x: math.sin(math.radians(x)),
         'cos': lambda x: math.cos(math.radians(x)),
         'tan': lambda x: math.tan(math.radians(x)), 'sqrt': math.sqrt,
         'log': math.log10, 'ln': math.log, 'abs': abs}


def calculate(expression):
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.Name) and node.id in ('pi', 'e'):
            return getattr(math, node.id)
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            a, b = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Pow) and abs(b) > 100:
                raise ValueError('Exponent too large')
            value = OPS[type(node.op)](a, b)
            if not isinstance(value, (int, float)) or abs(value) > 1e100:
                raise ValueError('Result outside supported range')
            return value
        if isinstance(node, ast.UnaryOp) and type(node.op) in (ast.UAdd, ast.USub):
            return visit(node.operand) * (-1 if isinstance(node.op, ast.USub) else 1)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in FUNCS and len(node.args) == 1 and not node.keywords:
            return FUNCS[node.func.id](visit(node.args[0]))
        raise ValueError('Unsupported expression')
    if len(expression) > 200:
        raise ValueError('Expression too long')
    return visit(ast.parse(expression.replace('^', '**'), mode='eval').body)


if __name__ == '__main__':
    history = []
    print('Try: sin(30) + sqrt(16). Type quit to exit.')
    while True:
        try:
            text = input('> ').strip()
            if text == 'quit': break
            if text == 'history':
                print('\n'.join(history) or 'No calculations yet')
                continue
            result = calculate(text)
            history.append(f'{text} = {result}')
            print(result)
        except (ValueError, SyntaxError, ArithmeticError) as error:
            print(error)
        except (EOFError, KeyboardInterrupt):
            break
