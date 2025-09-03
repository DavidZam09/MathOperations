"""
Demostración completa del Software de Operaciones Matemáticas
Muestra todas las funcionalidades implementadas
"""

from math_operations import MathCalculator, ExpressionTree, LogarithmCalculator, MathConstant
import time


def print_section(title: str):
    """Imprime un encabezado de sección"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80)


def print_subsection(title: str):
    """Imprime un encabezado de subsección"""
    print(f"\n--- {title} ---")


def demonstrate_constants():
    """Demuestra el cálculo de constantes matemáticas"""
    print_section("CONSTANTES MATEMÁTICAS")
    
    print_subsection("Número de Euler (e)")
    e_calculated = MathConstant.euler_number(50)
    print(f"e calculado (50 términos): {e_calculated:.15f}")
    print(f"e real:                    2.718281828459045")
    print(f"Error:                     {abs(e_calculated - 2.718281828459045):.2e}")
    
    print_subsection("Número Pi (π)")
    pi_calculated = MathConstant.pi_number(1000)
    print(f"π calculado (1000 términos): {pi_calculated:.15f}")
    print(f"π real:                     3.141592653589793")
    print(f"Error:                      {abs(pi_calculated - 3.141592653589793):.2e}")
    
    print_subsection("Constantes Físicas")
    constants = {
        'Avogadro': MathConstant.avogadro_constant(),
        'Planck': MathConstant.planck_constant(),
        'Velocidad de la luz': MathConstant.speed_of_light()
    }
    
    for name, value in constants.items():
        print(f"{name}: {value:.6e}")


def demonstrate_logarithms():
    """Demuestra el cálculo de logaritmos"""
    print_section("CÁLCULO DE LOGARITMOS")
    
    print_subsection("Logaritmos Naturales")
    test_values = [0.5, 1, 2, 2.718281828, 5, 10, 100]
    
    for x in test_values:
        try:
            ln_calculated = LogarithmCalculator.natural_log(x, 100)
            import math
            ln_real = math.log(x)
            error = abs(ln_calculated - ln_real)
            
            print(f"ln({x:6.3f}) = {ln_calculated:12.10f} (error: {error:.2e})")
        except ValueError as e:
            print(f"ln({x:6.3f}) = Error: {e}")
    
    print_subsection("Logaritmos en Diferentes Bases")
    bases = [2, 10, 3]
    x = 8
    
    for base in bases:
        try:
            log_calculated = LogarithmCalculator.log_base(x, base, 100)
            import math
            log_real = math.log(x) / math.log(base)
            error = abs(log_calculated - log_real)
            
            print(f"log_{base}({x}) = {log_calculated:12.10f} (error: {error:.2e})")
        except ValueError as e:
            print(f"log_{base}({x}) = Error: {e}")


def demonstrate_expression_tree():
    """Demuestra el uso del árbol de expresiones"""
    print_section("ÁRBOL DE EXPRESIONES")
    
    tree = ExpressionTree()
    
    print_subsection("Creación Manual de Árbol")
    # Crear: ln(e^2) + sqrt(16)
    e_node = tree.create_variable_node('e')
    two_node = tree.create_number_node(2.0)
    power_node = tree.create_binary_node(e_node, two_node, '^')
    ln_node = tree.create_unary_node(power_node, 'ln')
    
    sixteen_node = tree.create_number_node(16.0)
    sqrt_node = tree.create_unary_node(sixteen_node, 'sqrt')
    
    final_node = tree.create_binary_node(ln_node, sqrt_node, '+')
    
    print(f"Expresión: {final_node.to_string()}")
    print(f"Resultado: {final_node.evaluate():.15f}")
    
    print_subsection("Evaluación de Expresiones")
    expressions = [
        "e",
        "pi",
        "ln(e)",
        "sqrt(16)",
        "2*pi",
        "e^2",
        "ln(e^2)",
        "sqrt(pi^2)",
        "ln(1)",
        "e^ln(2)"
    ]
    
    for expr in expressions:
        try:
            result = tree.evaluate_expression(expr)
            print(f"{expr:15} = {result:15.10f}")
        except ValueError as e:
            print(f"{expr:15} = Error: {e}")


def demonstrate_variables():
    """Demuestra el uso de variables personalizadas"""
    print_section("VARIABLES PERSONALIZADAS")
    
    calculator = MathCalculator()
    
    print_subsection("Establecer Variables")
    variables = {
        'x': 5.0,
        'y': 2.0,
        'z': 3.14159,
        'mass': 1.67e-27,  # masa del protón en kg
        'energy': 1.6e-19   # eV en julios
    }
    
    for name, value in variables.items():
        calculator.set_variable(name, value)
        print(f"{name} = {value}")
    
    print_subsection("Expresiones con Variables")
    expressions = [
        "x + y",
        "x * y",
        "ln(x)",
        "sqrt(x^2 + y^2)",
        "mass * c^2",
        "energy / planck"
    ]
    
    for expr in expressions:
        try:
            result = calculator.evaluate_expression(expr)
            print(f"{expr:20} = {result:15.6e}")
        except ValueError as e:
            print(f"{expr:20} = Error: {e}")


def demonstrate_avogadro_operations():
    """Demuestra operaciones con la constante de Avogadro"""
    print_section("OPERACIONES CON CONSTANTE DE AVOGADRO")
    
    calculator = MathCalculator()
    avogadro = calculator.get_constant('avogadro')
    
    print_subsection("Conversiones Mol-Molécula")
    moles_values = [1, 0.5, 2.5, 1e-3, 1e-6]
    
    print("Moles → Moléculas:")
    for moles in moles_values:
        molecules = moles * avogadro
        print(f"{moles:10.6f} moles = {molecules:15.6e} moléculas")
    
    print("\nMoléculas → Moles:")
    molecule_values = [avogadro, avogadro/2, avogadro*2, 1e20, 1e15]
    for molecules in molecule_values:
        moles = molecules / avogadro
        print(f"{molecules:15.6e} moléculas = {moles:10.6f} moles")
    
    print_subsection("Cálculos de Masa Molar")
    # Ejemplo: agua (H2O)
    molar_mass_h2o = 18.015  # g/mol
    mass_h2o = 1.0  # gramos
    
    moles_h2o = mass_h2o / molar_mass_h2o
    molecules_h2o = moles_h2o * avogadro
    
    print(f"Masa de agua: {mass_h2o} g")
    print(f"Masa molar H2O: {molar_mass_h2o} g/mol")
    print(f"Moles: {moles_h2o:.6f}")
    print(f"Moléculas: {molecules_h2o:.6e}")


def demonstrate_precision_comparison():
    """Demuestra la precisión de los cálculos"""
    print_section("ANÁLISIS DE PRECISIÓN")
    
    print_subsection("Logaritmo Natural - Diferentes Precisiones")
    x = 2.0
    precisions = [10, 50, 100, 200]
    
    import math
    real_value = math.log(x)
    
    print(f"Valor real ln({x}): {real_value:.15f}")
    print()
    
    for precision in precisions:
        calculated = LogarithmCalculator.natural_log(x, precision)
        error = abs(calculated - real_value)
        print(f"Precisión {precision:3d}: {calculated:.15f} (error: {error:.2e})")
    
    print_subsection("Constante de Euler - Diferentes Precisiones")
    precisions = [10, 20, 50, 100]
    real_e = 2.718281828459045
    
    print(f"Valor real e: {real_e:.15f}")
    print()
    
    for precision in precisions:
        calculated = MathConstant.euler_number(precision)
        error = abs(calculated - real_e)
        print(f"Precisión {precision:3d}: {calculated:.15f} (error: {error:.2e})")


def demonstrate_recursive_algorithms():
    """Demuestra algoritmos recursivos implementados"""
    print_section("ALGORITMOS RECURSIVOS")
    
    print_subsection("Cálculo de Factorial")
    def factorial_recursive(n):
        if n < 0:
            raise ValueError("Factorial no definido para números negativos")
        if n <= 1:
            return 1
        return n * factorial_recursive(n - 1)
    
    for n in range(1, 11):
        result = factorial_recursive(n)
        print(f"{n:2d}! = {result:10d}")
    
    print_subsection("Serie de Taylor para Seno")
    def sin_taylor(x, n_terms=20):
        """Calcula seno usando series de Taylor recursivamente"""
        if n_terms == 0:
            return 0.0
        
        term = ((-1) ** (n_terms - 1)) * (x ** (2 * (n_terms - 1) + 1)) / factorial_recursive(2 * (n_terms - 1) + 1)
        return term + sin_taylor(x, n_terms - 1)
    
    import math
    angles = [0, math.pi/6, math.pi/4, math.pi/3, math.pi/2]
    
    print("Ángulo    Calculado    Real        Error")
    for angle in angles:
        calculated = sin_taylor(angle)
        real = math.sin(angle)
        error = abs(calculated - real)
        print(f"{angle:6.3f}    {calculated:10.7f}  {real:10.7f}  {error:.2e}")


def main():
    """Función principal de demostración"""
    print("DEMOSTRACIÓN COMPLETA DEL SOFTWARE DE OPERACIONES MATEMÁTICAS")
    print("Implementado con programación orientada a objetos, árboles de expresión y recursividad")
    print("Sin uso de librerías externas")
    
    start_time = time.time()
    
    try:
        demonstrate_constants()
        demonstrate_logarithms()
        demonstrate_expression_tree()
        demonstrate_variables()
        demonstrate_avogadro_operations()
        demonstrate_precision_comparison()
        demonstrate_recursive_algorithms()
        
        end_time = time.time()
        
        print_section("RESUMEN")
        print(f"Tiempo total de ejecución: {end_time - start_time:.2f} segundos")
        print("Todas las demostraciones completadas exitosamente.")
        print("\nCaracterísticas implementadas:")
        print("✓ Cálculo de logaritmos naturales con series de Taylor")
        print("✓ Constantes matemáticas fundamentales")
        print("✓ Constante de Avogadro y operaciones relacionadas")
        print("✓ Árbol de expresiones para evaluar operaciones complejas")
        print("✓ Sistema de variables personalizadas")
        print("✓ Algoritmos recursivos para factoriales y series")
        print("✓ Análisis de precisión y comparación con valores reales")
        print("✓ Programación orientada a objetos")
        print("✓ Sin dependencias externas")
        
    except Exception as e:
        print(f"\nError durante la demostración: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
