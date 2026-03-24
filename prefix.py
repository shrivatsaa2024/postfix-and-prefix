def evaluate_prefix(expression):
    stack = []

    tokens = expression.split()[::-1]

    for token in tokens:
        if token.lstrip('-').isdigit():
            stack.append(int(token))
        else:
            a = stack.pop()
            b = stack.pop()

            if token == '+':
                stack.append(a + b)

            elif token == '-':
                stack.append(a - b)

            elif token == '*':
                stack.append(a * b)

            elif token == '/':
                stack.append(a // b)

            # Comparison Operators
            elif token == '>':
                stack.append(a > b)

            elif token == '<':
                stack.append(a < b)

            elif token == '>=':
                stack.append(a >= b)

            elif token == '<=':
                stack.append(a <= b)

            elif token == '==':
                stack.append(a == b)

            elif token == '!=':
                stack.append(a != b)

            # Logical Operators
            elif token == 'and':
                stack.append(a and b)

            elif token == 'or':
                stack.append(a or b)

    return stack.pop()