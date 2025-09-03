"""
Interfaz de Usuario para el Software de Operaciones Matemáticas
Proporciona una interfaz interactiva para usar todas las funcionalidades
"""

from math_operations import MathCalculator
import sys


class MathCalculatorUI:
    """Interfaz de usuario para la calculadora matemática"""
    
    def __init__(self):
        self.calculator = MathCalculator()
        self.running = True
    
    def display_menu(self):
        """Muestra el menú principal"""
        print("\n" + "="*60)
        print("    SOFTWARE DE OPERACIONES MATEMÁTICAS AVANZADAS")
        print("="*60)
        print("1. Calcular logaritmo natural")
        print("2. Calcular logaritmo en base específica")
        print("3. Mostrar constantes matemáticas")
        print("4. Evaluar expresión matemática")
        print("5. Establecer variable personalizada")
        print("6. Operaciones con constantes de Avogadro")
        print("7. Demostración de árbol de expresiones")
        print("8. Ayuda")
        print("9. Salir")
        print("="*60)
    
    def get_user_input(self, prompt: str) -> str:
        """Obtiene entrada del usuario"""
        try:
            return input(prompt).strip()
        except KeyboardInterrupt:
            print("\n\nOperación cancelada por el usuario.")
            return ""
    
    def get_number_input(self, prompt: str) -> float:
        """Obtiene un número del usuario"""
        while True:
            try:
                value = self.get_user_input(prompt)
                if not value:
                    return None
                return float(value)
            except ValueError:
                print("Error: Por favor ingrese un número válido.")
    
    def calculate_natural_log(self):
        """Calcula logaritmo natural"""
        print("\n--- CALCULAR LOGARITMO NATURAL ---")
        x = self.get_number_input("Ingrese el valor para calcular ln(x): ")
        if x is None:
            return
        
        precision = self.get_number_input("Ingrese la precisión (número de términos, por defecto 100): ")
        if precision is None:
            precision = 100
        else:
            precision = int(precision)
        
        try:
            result = self.calculator.calculate_natural_log(x, precision)
            print(f"\nln({x}) = {result:.15f}")
            
            # Comparar con el valor real si es posible
            import math
            real_value = math.log(x)
            error = abs(result - real_value)
            print(f"Valor real: {real_value:.15f}")
            print(f"Error absoluto: {error:.2e}")
            
        except ValueError as e:
            print(f"Error: {e}")
    
    def calculate_log_base(self):
        """Calcula logaritmo en base específica"""
        print("\n--- CALCULAR LOGARITMO EN BASE ESPECÍFICA ---")
        x = self.get_number_input("Ingrese el valor: ")
        if x is None:
            return
        
        base = self.get_number_input("Ingrese la base: ")
        if base is None:
            return
        
        precision = self.get_number_input("Ingrese la precisión (por defecto 100): ")
        if precision is None:
            precision = 100
        else:
            precision = int(precision)
        
        try:
            result = self.calculator.calculate_log_base(x, base, precision)
            print(f"\nlog_{base}({x}) = {result:.15f}")
            
            # Comparar con el valor real
            import math
            real_value = math.log(x) / math.log(base)
            error = abs(result - real_value)
            print(f"Valor real: {real_value:.15f}")
            print(f"Error absoluto: {error:.2e}")
            
        except ValueError as e:
            print(f"Error: {e}")
    
    def show_constants(self):
        """Muestra las constantes matemáticas"""
        print("\n--- CONSTANTES MATEMÁTICAS ---")
        constants = self.calculator.get_available_constants()
        
        for name, value in constants.items():
            print(f"{name.upper()}: {value:.15e}")
        
        print("\nDescripciones:")
        print("e: Número de Euler (base de logaritmos naturales)")
        print("π: Pi (relación entre circunferencia y diámetro)")
        print("avogadro: Constante de Avogadro (mol⁻¹)")
        print("planck: Constante de Planck (J⋅s)")
        print("c: Velocidad de la luz en el vacío (m/s)")
    
    def evaluate_expression(self):
        """Evalúa una expresión matemática"""
        print("\n--- EVALUAR EXPRESIÓN MATEMÁTICA ---")
        print("Operaciones disponibles:")
        print("- Números: 1, 2.5, 1e-3")
        print("- Constantes: e, pi, avogadro, planck, c")
        print("- Operaciones: +, -, *, /, ^")
        print("- Funciones: ln(x), sqrt(x)")
        print("- Variables: use set_variable primero")
        
        expression = self.get_user_input("\nIngrese la expresión: ")
        if not expression:
            return
        
        try:
            result = self.calculator.evaluate_expression(expression)
            print(f"\n{expression} = {result:.15f}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def set_variable(self):
        """Establece una variable personalizada"""
        print("\n--- ESTABLECER VARIABLE PERSONALIZADA ---")
        name = self.get_user_input("Ingrese el nombre de la variable: ")
        if not name:
            return
        
        value = self.get_number_input("Ingrese el valor: ")
        if value is None:
            return
        
        self.calculator.set_variable(name, value)
        print(f"Variable '{name}' establecida con valor {value}")
    
    def avogadro_operations(self):
        """Operaciones con constantes de Avogadro"""
        print("\n--- OPERACIONES CON CONSTANTE DE AVOGADRO ---")
        avogadro = self.calculator.get_constant('avogadro')
        print(f"Constante de Avogadro: {avogadro:.6e} mol⁻¹")
        
        print("\nOpciones:")
        print("1. Calcular número de moléculas")
        print("2. Calcular moles a partir de moléculas")
        print("3. Conversiones de masa molar")
        
        choice = self.get_user_input("Seleccione una opción (1-3): ")
        
        if choice == "1":
            moles = self.get_number_input("Ingrese el número de moles: ")
            if moles is not None:
                molecules = moles * avogadro
                print(f"{moles} moles = {molecules:.6e} moléculas")
        
        elif choice == "2":
            molecules = self.get_number_input("Ingrese el número de moléculas: ")
            if molecules is not None:
                moles = molecules / avogadro
                print(f"{molecules:.6e} moléculas = {moles:.6e} moles")
        
        elif choice == "3":
            mass = self.get_number_input("Ingrese la masa en gramos: ")
            molar_mass = self.get_number_input("Ingrese la masa molar (g/mol): ")
            if mass is not None and molar_mass is not None:
                moles = mass / molar_mass
                molecules = moles * avogadro
                print(f"Masa: {mass} g")
                print(f"Moles: {moles:.6e}")
                print(f"Moléculas: {molecules:.6e}")
    
    def demonstrate_expression_tree(self):
        """Demuestra el uso del árbol de expresiones"""
        print("\n--- DEMOSTRACIÓN DE ÁRBOL DE EXPRESIONES ---")
        print("Creando un árbol de expresión para: ln(e^2) + sqrt(16)")
        
        # Crear nodos del árbol
        e_node = self.calculator.expression_tree.create_variable_node('e')
        two_node = self.calculator.expression_tree.create_number_node(2.0)
        power_node = self.calculator.expression_tree.create_binary_node(e_node, two_node, '^')
        ln_node = self.calculator.expression_tree.create_unary_node(power_node, 'ln')
        
        sixteen_node = self.calculator.expression_tree.create_number_node(16.0)
        sqrt_node = self.calculator.expression_tree.create_unary_node(sixteen_node, 'sqrt')
        
        final_node = self.calculator.expression_tree.create_binary_node(ln_node, sqrt_node, '+')
        
        print(f"Estructura del árbol: {final_node.to_string()}")
        print(f"Resultado: {final_node.evaluate():.15f}")
        
        # Verificar con evaluación directa
        direct_result = self.calculator.evaluate_expression("ln(e^2) + sqrt(16)")
        print(f"Verificación directa: {direct_result:.15f}")
    
    def show_help(self):
        """Muestra la ayuda"""
        print("\n--- AYUDA ---")
        print("Este software implementa operaciones matemáticas avanzadas usando:")
        print("- Programación orientada a objetos")
        print("- Árboles de expresión para evaluar operaciones complejas")
        print("- Recursividad para cálculos como factoriales y series de Taylor")
        print("- Algoritmos numéricos sin librerías externas")
        print("\nCaracterísticas principales:")
        print("• Cálculo de logaritmos naturales usando series de Taylor")
        print("• Constantes matemáticas fundamentales")
        print("• Evaluación de expresiones matemáticas complejas")
        print("• Sistema de variables personalizadas")
        print("• Operaciones con constantes físicas (Avogadro, Planck, etc.)")
        print("\nPrecisión:")
        print("• Los cálculos usan algoritmos de alta precisión")
        print("• Puedes ajustar la precisión en los cálculos de logaritmos")
        print("• Los errores se muestran comparando con valores de referencia")
    
    def run(self):
        """Ejecuta la interfaz principal"""
        print("Bienvenido al Software de Operaciones Matemáticas Avanzadas")
        print("Implementado con programación orientada a objetos y recursividad")
        
        while self.running:
            try:
                self.display_menu()
                choice = self.get_user_input("Seleccione una opción (1-9): ")
                
                if choice == "1":
                    self.calculate_natural_log()
                elif choice == "2":
                    self.calculate_log_base()
                elif choice == "3":
                    self.show_constants()
                elif choice == "4":
                    self.evaluate_expression()
                elif choice == "5":
                    self.set_variable()
                elif choice == "6":
                    self.avogadro_operations()
                elif choice == "7":
                    self.demonstrate_expression_tree()
                elif choice == "8":
                    self.show_help()
                elif choice == "9":
                    print("\n¡Gracias por usar el software!")
                    self.running = False
                else:
                    print("Opción no válida. Por favor seleccione 1-9.")
                
                if self.running:
                    input("\nPresione Enter para continuar...")
                    
            except KeyboardInterrupt:
                print("\n\nOperación cancelada. Saliendo...")
                self.running = False
            except Exception as e:
                print(f"\nError inesperado: {e}")
                input("Presione Enter para continuar...")


def main():
    """Función principal"""
    try:
        ui = MathCalculatorUI()
        ui.run()
    except Exception as e:
        print(f"Error fatal: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
