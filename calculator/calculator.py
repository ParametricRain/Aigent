import sys

def calculate(expression):
    def eval_term(term):
        parts = term.split('*')
        result = 1
        for part in parts:
            result *= int(part)
        return result

    terms = expression.split('+')
    total = 0
    for term in terms:
        total += eval_term(term)
    return total

if __name__ == '__main__':
    if len(sys.argv) > 1:
        expression = sys.argv[1]
        print(calculate(expression))
    else:
        print("Please provide an expression as a command-line argument.")