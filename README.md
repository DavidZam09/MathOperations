# Software de Operaciones Matemáticas Avanzadas

Un software completo en Python para realizar operaciones matemáticas avanzadas sin usar librerías externas. Implementado usando programación orientada a objetos, árboles de expresión y algoritmos recursivos.

## Características Principales

### 🔢 Operaciones Matemáticas
- **Logaritmos naturales**: Cálculo usando series de Taylor
- **Logaritmos en cualquier base**: Implementación con cambio de base
- **Constantes matemáticas**: e, π, constante de Avogadro, Planck, velocidad de la luz
- **Expresiones complejas**: Evaluación usando árboles de expresión

### 🏗️ Arquitectura del Software
- **Programación orientada a objetos**: Clases bien estructuradas
- **Árboles de expresión**: Para evaluar operaciones matemáticas complejas
- **Algoritmos recursivos**: Para factoriales, series de Taylor, etc.
- **Sin dependencias externas**: Todo implementado desde cero

### 🧮 Funcionalidades Específicas
- Cálculo de logaritmos naturales con precisión configurable
- Constantes físicas fundamentales
- Operaciones con la constante de Avogadro (conversiones mol-molécula)
- Sistema de variables personalizadas
- Evaluación de expresiones matemáticas complejas

## Archivos del Proyecto

### `math_operations.py`
Archivo principal que contiene todas las clases y funcionalidades:
- `MathConstant`: Manejo de constantes matemáticas
- `LogarithmCalculator`: Cálculo de logaritmos
- `ExpressionNode`: Nodos abstractos para el árbol de expresiones
- `ExpressionTree`: Árbol para evaluar expresiones complejas
- `MathCalculator`: Clase principal que integra todas las funcionalidades

### `math_calculator_ui.py`
Interfaz de usuario interactiva con menú de opciones:
- Menú principal con 9 opciones
- Entrada de datos interactiva
- Validación de errores
- Comparación con valores reales

### `demo.py`
Demostración completa de todas las funcionalidades:
- Cálculo de constantes
- Análisis de precisión
- Operaciones con logaritmos
- Uso del árbol de expresiones
- Algoritmos recursivos

## Cómo Usar el Software

### 1. Ejecutar la Interfaz Interactiva
```bash
python math_calculator_ui.py
```

### 2. Ejecutar la Demostración Completa
```bash
python demo.py
```

### 3. Usar como Módulo
```python
from math_operations import MathCalculator

calculator = MathCalculator()

# Calcular logaritmo natural
ln_result = calculator.calculate_natural_log(2.0)

# Obtener constantes
e_value = calculator.get_constant('e')
avogadro = calculator.get_constant('avogadro')

# Evaluar expresiones
result = calculator.evaluate_expression('ln(e^2) + sqrt(16)')
```

## Ejemplos de Uso

### Cálculo de Logaritmos
```python
# Logaritmo natural
ln_2 = calculator.calculate_natural_log(2.0, precision=100)

# Logaritmo en base 10
log_10_100 = calculator.calculate_log_base(100, 10)
```

### Constantes Matemáticas
```python
# Obtener constantes
e = calculator.get_constant('e')           # 2.718281828...
pi = calculator.get_constant('pi')         # 3.141592653...
avogadro = calculator.get_constant('avogadro')  # 6.02214076e23
```

### Expresiones Complejas
```python
# Expresiones soportadas
result1 = calculator.evaluate_expression('ln(e)')        # 1.0
result2 = calculator.evaluate_expression('sqrt(16)')     # 4.0
result3 = calculator.evaluate_expression('2*pi')         # 6.283185...
result4 = calculator.evaluate_expression('e^2')          # 7.389056...
```

### Variables Personalizadas
```python
# Establecer variables
calculator.set_variable('x', 5.0)
calculator.set_variable('y', 2.0)

# Usar en expresiones
result = calculator.evaluate_expression('x + y')  # 7.0
result = calculator.evaluate_expression('ln(x)')  # 1.609437...
```

### Operaciones con Constante de Avogadro
```python
avogadro = calculator.get_constant('avogadro')

# Convertir moles a moléculas
moles = 2.5
molecules = moles * avogadro

# Convertir moléculas a moles
molecules = 1e20
moles = molecules / avogadro
```

## Algoritmos Implementados

### Series de Taylor para Logaritmos
```
ln(1+x) = x - x²/2 + x³/3 - x⁴/4 + ...
```

### Método de Newton para Raíz Cuadrada
```
x_{n+1} = (x_n + a/x_n) / 2
```

### Serie de Leibniz para π
```
π = 4 * (1 - 1/3 + 1/5 - 1/7 + ...)
```

### Serie de Taylor para e
```
e = 1 + 1/1! + 1/2! + 1/3! + ...
```

## Precisión y Rendimiento

- **Logaritmos**: Precisión configurable (por defecto 100 términos)
- **Constantes**: Cálculo con alta precisión
- **Comparación**: Se muestran errores comparando con valores reales
- **Optimización**: Algoritmos eficientes sin dependencias externas

## Estructura de Clases

```
MathCalculator
├── MathConstant
│   ├── euler_number()
│   ├── pi_number()
│   ├── avogadro_constant()
│   └── ...
├── LogarithmCalculator
│   ├── natural_log()
│   └── log_base()
└── ExpressionTree
    ├── ExpressionNode (abstracto)
    │   ├── NumberNode
    │   ├── VariableNode
    │   ├── BinaryOperationNode
    │   └── UnaryOperationNode
    └── evaluate_expression()
```

## Requisitos

- Python 3.6 o superior
- No se requieren librerías externas
- Compatible con Windows, Linux y macOS

## Características Técnicas

- **Sin dependencias externas**: Todo implementado desde cero
- **Programación orientada a objetos**: Código modular y reutilizable
- **Árboles de expresión**: Para evaluar operaciones complejas
- **Algoritmos recursivos**: Para cálculos matemáticos
- **Manejo de errores**: Validación robusta de entradas
- **Interfaz amigable**: Menú interactivo fácil de usar

## Ejemplos de Salida

### Constantes Matemáticas
```
e: 2.718281828459045e+00
π: 3.141592653589793e+00
avogadro: 6.022140760000000e+23
```

### Logaritmos
```
ln(2.000) = 0.6931471806 (error: 1.11e-16)
ln(10.000) = 2.3025850930 (error: 2.22e-16)
```

### Expresiones
```
ln(e^2) + sqrt(16) = 6.0000000000
2*pi = 6.2831853072
```

Este software demuestra cómo implementar operaciones matemáticas avanzadas usando solo Python puro, sin librerías externas, con una arquitectura limpia y bien estructurada.
