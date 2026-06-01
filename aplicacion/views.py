from django.shortcuts import render

def suma(numeros):
    return sum(numeros)
def promedio(numeros):
    return sum(numeros) / len(numeros) 
def numeroMayor(numeros):
    return max(numeros)
def numeroMenor(numeros):
    return min(numeros)
def numeroPar(numeros):
    return list(filter(lambda x: x % 2 == 0, numeros))
def numeroImpar(numeros):
    return list(filter(lambda x: x % 2 != 0, numeros))
def numerosCuadrados(numeros):
    return list(map(lambda x: x ** 2, numeros))
def numerosCubos(numeros):
    return list(map(lambda x: x ** 3, numeros))

# Create your views here.
def analizador(request):
    if request.method == 'POST':
        numeros_usuario = request.POST.get('numeros')
        try:
            numeros = list(map(int, numeros_usuario.split(',')))
        except ValueError:
            return render(request, 'analizador.html', {'error': 'Por favor, ingresa solo números separados por comas.'})
        negativos = list(filter(lambda x: x < 0, numeros))
        if len(negativos) > 0:
            return render(request, 'analizador.html', {'error': 'Solo se permite el ingreso de números positivos.'})
        opcion = request.POST.get('opcion')
        if opcion == 'todos':
            datos = {
                'resultado': f'Suma: {suma(numeros)}, Promedio: {promedio(numeros)}, Número Mayor: {numeroMayor(numeros)}, Número Menor: {numeroMenor(numeros)}, Números Pares: {numeroPar(numeros)}, Números Impares: {numeroImpar(numeros)}, Números al Cuadrado: {numerosCuadrados(numeros)}, Números al Cubo: {numerosCubos(numeros)}'
            }
        elif opcion == 'suma':
            datos = {'resultado': f'Suma: {suma(numeros)}'}
        elif opcion == 'promedio':
            datos = {'resultado': f'Promedio: {promedio(numeros)}'}
        elif opcion == 'mayor':
            datos = {'resultado': f'Número Mayor: {numeroMayor(numeros)}'}
        elif opcion == 'menor':
            datos = {'resultado': f'Número Menor: {numeroMenor(numeros)}'}
        elif opcion == 'par':
            datos = {'resultado': f'Números Pares: {numeroPar(numeros)}'}
        elif opcion == 'impar':
            datos = {'resultado': f'Números Impares: {numeroImpar(numeros)}'}
        elif opcion == 'cuadrado':
            datos = {'resultado': f'Números al Cuadrado: {numerosCuadrados(numeros)}'}
        elif opcion == 'cubo':
            datos = {'resultado': f'Números al Cubo: {numerosCubos(numeros)}'}
        return render(request, 'analizador.html', datos)
    else:
      return render(request, 'analizador.html')
    