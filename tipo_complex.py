#******************************************************************
#Como crear numeros complejos en python
#******************************************************************

#Usando la sintaxis a + bj
print('')
numero_complejo_positivo = 33 + 12j
numero_complejo_negativo = -33 - 7j

print('El valor del numero complejo positivo es: ', numero_complejo_positivo)  # (33 + 12j)
print('El valor del numero complejo negativo es: ', numero_complejo_negativo)  # (-33 - 7j)

#Usando la funcion complex
print('')
parte_real = 770
parte_imaginaria = 7
numero_complejo_desde_funcion_complex = complex(parte_real, parte_imaginaria)
print('El valor del numero complejo a partir de la funcion complex es:', numero_complejo_desde_funcion_complex)  # Salida: (770+7j)

# Si omites la parte imaginaria, se asume 0
numero_complejo_sin_parte_imaginaria = complex(10)
print('El valor del numero complejo sin parte imaginaria a partir de la funcion complex es:', numero_complejo_sin_parte_imaginaria)  # Salida: (10+0j)

#******************************************************************
#Atributos de los numeros complejos
#******************************************************************
print('')
a = 77 + 12j
print('La parte real del numero complejo es:', a.real)  # Parte real: 77.0
print('La parte imaginaria del numero complejo es:', a.imag)  # Parte imaginaria: 12.0

#******************************************************************
#Operaciones aritmeticas para operar numero complejos
#******************************************************************

#En la operacion suma se suman las partes reales y las partes imaginarias por separado.
print('')
b = 70 + 6j
c = 7 + 27j

suma_numeros_complejos = b + c 
#(70 + 7) + (6 + 27)j = 77 + 33j

resta_numeros_complejos = b - c
#(70 - 7) + (6 - 27)j = (63) + (-21)j = 63 - 21j

multiplicacion_numero_complejos = b * c
#= ((70 * 7) - (6 * 27)) + ((70 * 27) + (6 * 7))j 
#= ((490) - (162)) + ((1890) + (42))j 
#= 328 + 1932j

division_numeros_complejos = b / c
#= ((70 + 6j) * (7 - 27j)) / ((7 + 27j) * (7 - 27j))
#= (70*7 - 6*(-27)) + (70*(-27) + 6*7)j / 7^2 + 27^2
#= (490 + 162) + (-1890 + 42)j / 49 + 729
#= 652 - 1848j / 778
#= 652/778 - 1848/778j
#= 0.8380462724935733-2.3753213367609254j

potenciacion_numero_complejo = b ** 2
#= (a^2 - b^2) + (2ab)j
#= (70^2 - 6^2) + (2 * 70 * 6)j
#= (4900 - 36) + (840)j
#= 4864 + 840j


print('La suma de los numeros complejos es:', suma_numeros_complejos)
print('La resta de los numeros complejos es:', resta_numeros_complejos)
print('La multiplicacion de numeros complejos es:', multiplicacion_numero_complejos)
print('La division de numeros complejos es:', division_numeros_complejos)
print('El resultardo de elevar (70 + 6j) al cuadrado es:', potenciacion_numero_complejo)

#******************************************************************
#Conjugado de un numero complejo
#******************************************************************

#El conjugado de (a + bj) es (a - bj)
print('')
d = 77 + 7j
print('El conjugado del numero complejo "77 + 7j" es:', d.conjugate())

#******************************************************************
#Valor absoluto de un numero complejo
#******************************************************************
print('')
e = 30 + 3j
print('El valor absoluto del numero complejo "30 + 3j" es:', abs(e))

#***********************************************************************************
#Combinacion de los numeros de los numero complejos con numeros enteros y flotantes
#***********************************************************************************
print('')
f = 12 + 7j
g = 7
h = 6.66

print('Resultado de sumar un numero complejo con un entero:', f + g)
print('Resultado de restar un numero complejo con un entero:', f - g)
print('Resultado de multiplicar un numero complejo con un flotante:', f * h)
print('Resultado de dividir un numero complejo con un flotante:', f / h)

#***********************************************************************************
#Modulo cmath de Python
#***********************************************************************************
print('')

import cmath
i = 33 + 37j

print('Raiz cuadrada del numero complejo:', cmath.sqrt(i)) # (6.425660317234414+2.879081539741638j)
print('Logaritmo natural del numero complejo:', cmath.log(i)) # (3.90355164506299+0.842478945803713j)
print('Seno del numero complejo:', cmath.sin(i)) # (5859054724425476-77796045477372.88j)
print('Forma polar del numero complejo', cmath.polar(i)) # (49.57822102496216, 0.842478945803713)