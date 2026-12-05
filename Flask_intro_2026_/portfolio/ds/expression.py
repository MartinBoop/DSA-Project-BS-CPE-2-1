import re

PREC = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
RIGHT = {'^'}
TOKEN = re.compile(r'\s*(\d+\.?\d*|\.\d+|[A-Za-z_]\w*|[-+*/^()])')


def tokenize(text):
    tokens, pos, text = [], 0, text.strip()
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m:
            raise ValueError(f"Unexpected character '{text[pos]}'.")
        tokens.append(m.group(1))
        pos = m.end()
        while pos < len(text) and text[pos].isspace():
            pos += 1
    if not tokens:
        raise ValueError("Type an expression first.")
    return tokens


def infix_to_postfix(text):

    out, ops = [], []
    prev = None  # previous token kind: 'operand', 'op', '(' or ')'
    for t in tokenize(text):
        if t in PREC:
            if prev not in ('operand', ')'):
                raise ValueError("An operator is missing its left value.")
            while (ops and ops[-1] != '(' and
                   (PREC[ops[-1]] > PREC[t] or
                    (PREC[ops[-1]] == PREC[t] and t not in RIGHT))):
                out.append(ops.pop())
            ops.append(t)
            prev = 'op'
        elif t == '(':
            if prev in ('operand', ')'):
                raise ValueError("Missing an operator before '('.")
            ops.append(t)
            prev = '('
        elif t == ')':
            if prev in ('op', '(', None):
                raise ValueError("Empty or incomplete brackets.")
            while ops and ops[-1] != '(':
                out.append(ops.pop())
            if not ops:
                raise ValueError("Brackets don't match.")
            ops.pop()
            prev = ')'
        else:
            if prev in ('operand', ')'):
                raise ValueError("Missing an operator between values.")
            out.append(t)
            prev = 'operand'
    if prev in ('op', '('):
        raise ValueError("The expression ends too early.")
    while ops:
        op = ops.pop()
        if op == '(':
            raise ValueError("Brackets don't match.")
        out.append(op)
    return out


def evaluate_postfix(tokens):
    """Evaluate postfix tokens made only of numbers. Returns a number."""
    st = []
    for t in tokens:
        if t in PREC:
            b, a = st.pop(), st.pop()
            if t == '+':
                st.append(a + b)
            elif t == '-':
                st.append(a - b)
            elif t == '*':
                st.append(a * b)
            elif t == '/':
                if b == 0:
                    raise ValueError("Can't divide by zero.")
                st.append(a / b)
            else:
                st.append(a ** b)
        else:
            st.append(float(t))
    value = st[0]
    return int(value) if value == int(value) else round(value, 6)
