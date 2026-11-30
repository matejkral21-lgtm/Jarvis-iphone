"""Safe arithmetic calculator for JARVIS; expressions are parsed, never eval'd."""
from __future__ import annotations

import ast
import math
import operator


PLUGIN = {
    "name": "calculator",
    "description": (
        "Calculate exact arithmetic or common math functions when the user asks "
        "for a calculation. Accepts expressions such as 'sqrt(81) + 4**2', "
        "'(125 * 1.21) / 3', or 'sin(pi / 2)'. It does not execute code or access files."
    ),
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "expression": {
                "type": "STRING",
                "description": "A mathematical expression using supported arithmetic and functions.",
            },
        },
        "required": ["expression"],
    },
}


_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}
_FUNCTIONS = {
    "abs": abs,
    "ceil": math.ceil,
    "cos": math.cos,
    "factorial": math.factorial,
    "floor": math.floor,
    "log": math.log,
    "log10": math.log10,
    "max": max,
    "min": min,
    "round": round,
    "sin": math.sin,
    "sqrt": math.sqrt,
    "tan": math.tan,
}
_CONSTANTS = {"e": math.e, "pi": math.pi, "tau": math.tau}
_MAX_MAGNITUDE = 1e100


def _checked(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Only real numbers are supported.")
    try:
        finite = math.isfinite(value)
    except OverflowError as exc:
        raise ValueError("The result is too large.") from exc
    if not finite or abs(value) > _MAX_MAGNITUDE:
        raise ValueError("The result is outside the supported numeric range.")
    return value


def _evaluate(node):
    if isinstance(node, ast.Expression):
        return _evaluate(node.body)
    if isinstance(node, ast.Constant):
        return _checked(node.value)
    if isinstance(node, ast.Name) and node.id in _CONSTANTS:
        return _CONSTANTS[node.id]
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
        return _checked(_UNARY_OPERATORS[type(node.op)](_evaluate(node.operand)))
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
        left = _evaluate(node.left)
        right = _evaluate(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponents must be between -100 and 100.")
        return _checked(_BINARY_OPERATORS[type(node.op)](left, right))
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        function = _FUNCTIONS.get(node.func.id)
        if function is None or node.keywords:
            raise ValueError("That function is not supported.")
        args = [_evaluate(arg) for arg in node.args]
        if node.func.id == "factorial" and (
            len(args) != 1 or args[0] < 0 or int(args[0]) != args[0] or args[0] > 100
        ):
            raise ValueError("Factorial accepts whole numbers from 0 to 100.")
        if node.func.id in {"min", "max"} and not args:
            raise ValueError("min and max need at least one number.")
        if node.func.id == "round" and len(args) not in {1, 2}:
            raise ValueError("round accepts one number and an optional number of digits.")
        if node.func.id not in {"min", "max", "round"} and len(args) != 1:
            raise ValueError(f"{node.func.id} accepts exactly one number.")
        return _checked(function(*args))
    raise ValueError("Only numeric literals, arithmetic, pi/e/tau, and supported math functions are allowed.")


def calculate(expression: str):
    expression = expression.strip()
    if not expression:
        raise ValueError("Enter a mathematical expression.")
    if len(expression) > 200:
        raise ValueError("Expressions must be 200 characters or fewer.")
    tree = ast.parse(expression, mode="eval")
    if sum(1 for _ in ast.walk(tree)) > 100:
        raise ValueError("The expression is too complex.")
    return _evaluate(tree)


def run(parameters: dict, player=None, session_memory=None) -> str:
    expression = parameters.get("expression", "")
    if not isinstance(expression, str):
        return "Provide the calculation as text."
    try:
        result = calculate(expression)
        formatted = str(result) if isinstance(result, int) else f"{result:.12g}"
        return f"{expression.strip()} = {formatted}"
    except (SyntaxError, TypeError, ValueError, ZeroDivisionError, OverflowError) as exc:
        return f"I could not calculate that: {exc}"
