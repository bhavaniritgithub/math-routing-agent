import re
from sympy import symbols, Eq, solve, diff, integrate, sympify, S
from sympy.parsing.sympy_parser import parse_expr

class LocalSolver:
    def __init__(self):
        pass

    def try_solve(self, question: str):
        q = question.strip().lower()
        # linear equation like 2x+3=7 or x+3=7
        m = re.search(r'([+-]?\d*)x([+-]\d+)?=([+-]?\d+)', q.replace(' ', ''))
        if m:
            try:
                a = m.group(1)
                b = m.group(2) or '+0'
                c = m.group(3)
                a = int(a) if a not in ('','+','-') else (1 if a in ('','+') else -1)
                b = int(b.replace(' ', ''))
                c = int(c)
                x = symbols('x')
                eq = Eq(a*x + b, c)
                sol = solve(eq, x)
                steps = [
                    f"Start with: {a}x + {b} = {c}",
                    f"Subtract {b} from both sides: {a}x = {c - b}",
                    f"Divide both sides by {a}: x = {sol[0]}"
                ]
                return {"answer": str(sol[0]), "steps": steps}
            except Exception:
                pass
        # derivative
        if 'differentiat' in q or 'derivative' in q:
            try:
                expr = q.split('=')[-1].strip()
                expr = expr.replace('^','**')
                x = symbols('x')
                parsed = parse_expr(expr, evaluate=False)
                d = diff(parsed, x)
                steps = [f"f(x) = {expr}", f"Using differentiation rules: f'(x) = {str(d)}"]
                return {"answer": str(d), "steps": steps}
            except Exception:
                pass
        # integral
        if 'integral' in q or 'integrate' in q:
            try:
                expr = q
                if 'integral of' in q:
                    expr = q.split('integral of')[-1]
                expr = expr.replace('integrate','').replace('dx','').strip()
                expr = expr.replace('^','**')
                x = symbols('x')
                parsed = parse_expr(expr, evaluate=False)
                res = integrate(parsed, x)
                steps = [f"Integral of {expr} is {res}"]
                return {"answer": str(res), "steps": steps}
            except Exception:
                pass
        return None
