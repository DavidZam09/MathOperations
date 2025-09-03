"""
Software de Operaciones Matemáticas Avanzadas
Implementación sin librerías externas usando programación orientada a objetos,
árboles de expresión y recursividad.
"""

import math
from abc import ABC, abstractmethod
from typing import Union, List, Dict, Any


class MathConstant:
    """Clase para manejar constantes matemáticas"""
    
    @staticmethod
    def euler_number(precision: int = 50) -> float:
        """Calcula el número de Euler (e) usando series de Taylor"""
        e = 1.0
        factorial = 1.0
        
        for i in range(1, precision):
            factorial *= i
            e += 1.0 / factorial
        
        return e
    
    @staticmethod
    def pi_number(precision: int = 1000) -> float:
        """Calcula π usando la fórmula de Leibniz"""
        pi = 0.0
        for i in range(precision):
            pi += ((-1) ** i) / (2 * i + 1)
        return pi * 4
    
    @staticmethod
    def avogadro_constant() -> float:
        """Constante de Avogadro (mol⁻¹)"""
        return 6.02214076e23
    
    @staticmethod
    def planck_constant() -> float:
        """Constante de Planck (J⋅s)"""
        return 6.62607015e-34
    
    @staticmethod
    def speed_of_light() -> float:
        """Velocidad de la luz en el vacío (m/s)"""
        return 299792458.0


class LogarithmCalculator:
    """Calculadora de logaritmos naturales usando series de Taylor"""
    
    @staticmethod
    def natural_log(x: float, precision: int = 100) -> float:
        """
        Calcula ln(x) usando series de Taylor
        ln(1+x) = x - x²/2 + x³/3 - x⁴/4 + ...
        """
        if x <= 0:
            raise ValueError("El logaritmo natural solo está definido para números positivos")
        
        if x == 1:
            return 0.0
        
        # Para x > 1, usamos ln(x) = -ln(1/x)
        if x > 1:
            return -LogarithmCalculator.natural_log(1/x, precision)
        
        # Para 0 < x < 1, usamos la serie de Taylor
        if x < 1:
            # Ajustamos para usar ln(1 + u) donde u = x - 1
            u = x - 1
            if abs(u) >= 1:
                # Si x es muy pequeño, usamos ln(x) = ln(2) + ln(x/2)
                return LogarithmCalculator.natural_log(2, precision) + LogarithmCalculator.natural_log(x/2, precision)
            
            result = 0.0
            for n in range(1, precision):
                term = ((-1) ** (n + 1)) * (u ** n) / n
                result += term
                if abs(term) < 1e-15:  # Convergencia
                    break
            
            return result
        
        return 0.0
    
    @staticmethod
    def log_base(x: float, base: float, precision: int = 100) -> float:
        """Calcula logaritmo en cualquier base usando cambio de base"""
        if base <= 0 or base == 1:
            raise ValueError("La base debe ser positiva y diferente de 1")
        
        return LogarithmCalculator.natural_log(x, precision) / LogarithmCalculator.natural_log(base, precision)


class ExpressionNode(ABC):
    """Nodo abstracto para el árbol de expresiones"""
    
    @abstractmethod
    def evaluate(self) -> float:
        pass
    
    @abstractmethod
    def to_string(self) -> str:
        pass


class NumberNode(ExpressionNode):
    """Nodo para números constantes"""
    
    def __init__(self, value: float):
        self.value = value
    
    def evaluate(self) -> float:
        return self.value
    
    def to_string(self) -> str:
        return str(self.value)


class VariableNode(ExpressionNode):
    """Nodo para variables"""
    
    def __init__(self, name: str, value: float = 0.0):
        self.name = name
        self.value = value
    
    def evaluate(self) -> float:
        return self.value
    
    def to_string(self) -> str:
        return self.name


class BinaryOperationNode(ExpressionNode):
    """Nodo para operaciones binarias"""
    
    def __init__(self, left: ExpressionNode, right: ExpressionNode, operation: str):
        self.left = left
        self.right = right
        self.operation = operation
    
    def evaluate(self) -> float:
        left_val = self.left.evaluate()
        right_val = self.right.evaluate()
        
        if self.operation == '+':
            return left_val + right_val
        elif self.operation == '-':
            return left_val - right_val
        elif self.operation == '*':
            return left_val * right_val
        elif self.operation == '/':
            if right_val == 0:
                raise ValueError("División por cero")
            return left_val / right_val
        elif self.operation == '^':
            return left_val ** right_val
        else:
            raise ValueError(f"Operación no soportada: {self.operation}")
    
    def to_string(self) -> str:
        return f"({self.left.to_string()} {self.operation} {self.right.to_string()})"


class UnaryOperationNode(ExpressionNode):
    """Nodo para operaciones unarias"""
    
    def __init__(self, operand: ExpressionNode, operation: str):
        self.operand = operand
        self.operation = operation
    
    def evaluate(self) -> float:
        val = self.operand.evaluate()
        
        if self.operation == 'ln':
            return LogarithmCalculator.natural_log(val)
        elif self.operation == 'sin':
            return self._sin(val)
        elif self.operation == 'cos':
            return self._cos(val)
        elif self.operation == 'sqrt':
            if val < 0:
                raise ValueError("Raíz cuadrada de número negativo")
            return self._sqrt(val)
        elif self.operation == 'abs':
            return abs(val)
        else:
            raise ValueError(f"Operación unaria no soportada: {self.operation}")
    
    def _sin(self, x: float) -> float:
        """Calcula seno usando series de Taylor"""
        # Normalizar a [-π, π]
        pi = MathConstant.pi_number()
        x = x % (2 * pi)
        if x > pi:
            x -= 2 * pi
        
        result = 0.0
        for n in range(20):
            term = ((-1) ** n) * (x ** (2 * n + 1)) / self._factorial(2 * n + 1)
            result += term
        
        return result
    
    def _cos(self, x: float) -> float:
        """Calcula coseno usando series de Taylor"""
        # Normalizar a [-π, π]
        pi = MathConstant.pi_number()
        x = x % (2 * pi)
        if x > pi:
            x -= 2 * pi
        
        result = 0.0
        for n in range(20):
            term = ((-1) ** n) * (x ** (2 * n)) / self._factorial(2 * n)
            result += term
        
        return result
    
    def _sqrt(self, x: float) -> float:
        """Calcula raíz cuadrada usando método de Newton"""
        if x == 0:
            return 0.0
        if x < 0:
            raise ValueError("Raíz cuadrada de número negativo")
        
        # Método de Newton para raíz cuadrada
        guess = x / 2
        for _ in range(20):
            guess = (guess + x / guess) / 2
        
        return guess
    
    def _factorial(self, n: int) -> float:
        """Calcula factorial de forma recursiva"""
        if n < 0:
            raise ValueError("Factorial no definido para números negativos")
        if n <= 1:
            return 1.0
        return n * self._factorial(n - 1)
    
    def to_string(self) -> str:
        return f"{self.operation}({self.operand.to_string()})"


class ExpressionTree:
    """Árbol de expresiones para evaluar operaciones matemáticas complejas"""
    
    def __init__(self):
        self.variables: Dict[str, float] = {}
        self.constants = {
            'e': MathConstant.euler_number(),
            'pi': MathConstant.pi_number(),
            'avogadro': MathConstant.avogadro_constant(),
            'planck': MathConstant.planck_constant(),
            'c': MathConstant.speed_of_light()
        }
    
    def set_variable(self, name: str, value: float):
        """Establece el valor de una variable"""
        self.variables[name] = value
    
    def get_variable(self, name: str) -> float:
        """Obtiene el valor de una variable o constante"""
        if name in self.variables:
            return self.variables[name]
        elif name in self.constants:
            return self.constants[name]
        else:
            raise ValueError(f"Variable o constante '{name}' no encontrada")
    
    def create_number_node(self, value: float) -> NumberNode:
        """Crea un nodo de número"""
        return NumberNode(value)
    
    def create_variable_node(self, name: str) -> VariableNode:
        """Crea un nodo de variable"""
        value = self.get_variable(name)
        return VariableNode(name, value)
    
    def create_binary_node(self, left: ExpressionNode, right: ExpressionNode, operation: str) -> BinaryOperationNode:
        """Crea un nodo de operación binaria"""
        return BinaryOperationNode(left, right, operation)
    
    def create_unary_node(self, operand: ExpressionNode, operation: str) -> UnaryOperationNode:
        """Crea un nodo de operación unaria"""
        return UnaryOperationNode(operand, operation)
    
    def evaluate_expression(self, expression: str) -> float:
        """
        Evalúa una expresión matemática simple
        Formato: operación(argumentos) o número
        """
        expression = expression.strip().lower()
        
        # Manejar constantes
        if expression in self.constants:
            return self.constants[expression]
        
        # Manejar variables
        if expression in self.variables:
            return self.variables[expression]
        
        # Manejar números
        try:
            return float(expression)
        except ValueError:
            pass
        
        # Manejar operaciones unarias
        if expression.startswith('ln(') and expression.endswith(')'):
            arg = expression[3:-1]
            return LogarithmCalculator.natural_log(self.evaluate_expression(arg))
        
        if expression.startswith('sqrt(') and expression.endswith(')'):
            arg = expression[5:-1]
            val = self.evaluate_expression(arg)
            if val < 0:
                raise ValueError("Raíz cuadrada de número negativo")
            return self._sqrt(val)
        
        # Manejar operaciones binarias simples
        if '+' in expression:
            parts = expression.split('+', 1)
            return self.evaluate_expression(parts[0]) + self.evaluate_expression(parts[1])
        
        if '-' in expression and not expression.startswith('-'):
            parts = expression.split('-', 1)
            return self.evaluate_expression(parts[0]) - self.evaluate_expression(parts[1])
        
        if '*' in expression:
            parts = expression.split('*', 1)
            return self.evaluate_expression(parts[0]) * self.evaluate_expression(parts[1])
        
        if '/' in expression:
            parts = expression.split('/', 1)
            divisor = self.evaluate_expression(parts[1])
            if divisor == 0:
                raise ValueError("División por cero")
            return self.evaluate_expression(parts[0]) / divisor
        
        if '^' in expression:
            parts = expression.split('^', 1)
            return self.evaluate_expression(parts[0]) ** self.evaluate_expression(parts[1])
        
        raise ValueError(f"Expresión no reconocida: {expression}")
    
    def _sqrt(self, x: float) -> float:
        """Calcula raíz cuadrada usando método de Newton"""
        if x == 0:
            return 0.0
        if x < 0:
            raise ValueError("Raíz cuadrada de número negativo")
        
        guess = x / 2
        for _ in range(20):
            guess = (guess + x / guess) / 2
        
        return guess


class MathCalculator:
    """Calculadora principal que integra todas las funcionalidades"""
    
    def __init__(self):
        self.expression_tree = ExpressionTree()
        self.log_calculator = LogarithmCalculator()
        self.constants = MathConstant()
    
    def calculate_natural_log(self, x: float, precision: int = 100) -> float:
        """Calcula logaritmo natural"""
        return self.log_calculator.natural_log(x, precision)
    
    def calculate_log_base(self, x: float, base: float, precision: int = 100) -> float:
        """Calcula logaritmo en cualquier base"""
        return self.log_calculator.log_base(x, base, precision)
    
    def get_constant(self, name: str) -> float:
        """Obtiene una constante matemática"""
        if name.lower() == 'e':
            return self.constants.euler_number()
        elif name.lower() == 'pi':
            return self.constants.pi_number()
        elif name.lower() == 'avogadro':
            return self.constants.avogadro_constant()
        elif name.lower() == 'planck':
            return self.constants.planck_constant()
        elif name.lower() == 'c':
            return self.constants.speed_of_light()
        else:
            raise ValueError(f"Constante '{name}' no reconocida")
    
    def evaluate_expression(self, expression: str) -> float:
        """Evalúa una expresión matemática"""
        return self.expression_tree.evaluate_expression(expression)
    
    def set_variable(self, name: str, value: float):
        """Establece una variable"""
        self.expression_tree.set_variable(name, value)
    
    def get_available_constants(self) -> Dict[str, float]:
        """Obtiene todas las constantes disponibles"""
        return {
            'e': self.constants.euler_number(),
            'pi': self.constants.pi_number(),
            'avogadro': self.constants.avogadro_constant(),
            'planck': self.constants.planck_constant(),
            'c': self.constants.speed_of_light()
        }


def main():
    """Función principal para demostrar el uso del software"""
    calculator = MathCalculator()
    
    print("=== Software de Operaciones Matemáticas Avanzadas ===")
    print("Implementado con programación orientada a objetos, árboles de expresión y recursividad")
    print()
    
    # Demostrar constantes
    print("Constantes matemáticas:")
    constants = calculator.get_available_constants()
    for name, value in constants.items():
        print(f"  {name}: {value}")
    print()
    
    # Demostrar logaritmos naturales
    print("Logaritmos naturales:")
    test_values = [1, 2, 2.718281828, 10, 100]
    for x in test_values:
        try:
            ln_x = calculator.calculate_natural_log(x)
            print(f"  ln({x}) = {ln_x:.10f}")
        except ValueError as e:
            print(f"  ln({x}) = Error: {e}")
    print()
    
    # Demostrar logaritmos en diferentes bases
    print("Logaritmos en diferentes bases:")
    print(f"  log₂(8) = {calculator.calculate_log_base(8, 2):.10f}")
    print(f"  log₁₀(100) = {calculator.calculate_log_base(100, 10):.10f}")
    print()
    
    # Demostrar expresiones complejas
    print("Expresiones complejas:")
    expressions = [
        "e",
        "pi",
        "ln(e)",
        "sqrt(16)",
        "2*pi",
        "e^2",
        "ln(e^2)"
    ]
    
    for expr in expressions:
        try:
            result = calculator.evaluate_expression(expr)
            print(f"  {expr} = {result:.10f}")
        except ValueError as e:
            print(f"  {expr} = Error: {e}")
    print()
    
    # Demostrar variables
    print("Variables personalizadas:")
    calculator.set_variable('x', 5.0)
    calculator.set_variable('y', 2.0)
    print(f"  x = 5.0, y = 2.0")
    print(f"  x + y = {calculator.evaluate_expression('x + y'):.10f}")
    print(f"  x * y = {calculator.evaluate_expression('x * y'):.10f}")
    print(f"  ln(x) = {calculator.evaluate_expression('ln(x)'):.10f}")


if __name__ == "__main__":
    main()
