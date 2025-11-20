# Ejecucion del PipeLine

1. **Activación** : Se ejecuta automáticamente al hacer push o pull_request a la rama main.

2. **Checkout** : Obtiene el código del repositorio para trabajar sobre él.

3. **Configuración de Python** : Instala la versión 3.10 para correr el proyecto y las herramientas.

4. **Instalación de dependencias** : Actualiza pip e instala flake8, pytest y pytest-cov (y requirements.txt si existe).

5. **Linter (flake8)** : Revisa el código y marca errores críticos; si hay errores el flujo se detiene.

6. **Build** : Compila a bytecode (compileall) para detectar problemas de sintaxis antes de probar.

7. **Pruebas con cobertura** : Ejecuta pytest midiendo cobertura sobre src y exige mínimo 80%; si fallan tests o baja la cobertura se corta el workflow.

8. **Resultado final** : Si todas las etapas pasan el pipeline termina correcto; cualquier fallo interrumpe el proceso.


# RESPUESTAS
## PARTE 1

 1. Explicar la diferencia entre CI y CD

    ***R//*** CI se enfoca en el desarrollo para detectar los errores de manera temprana y CD es en produccion toma lo validado por CI y lo despliega

 2. preguntas multiples

    ***2.1.*** Lenguaje Utilizado
    
    ***R//*** utilice python por su facilidad de uso y porque ya estoy familiarizado con su sintaxis

    ***2.2.*** Linter utilizado

    ***R//*** utilice Flake8 porque al buscar en la documentacion de github este era recomendado

    ***2.3.*** Herramienta de cobertura a utilizar

    ***R//*** utlice pytest porque al buscar en la documentacion de github este era recomendado

    ***2.4*** Umbral en 80%
    ***R//*** Un umbral de 80–85% asegura buena calidad de software sin forzar la creación de tests innecesarios, equilibrando esfuerzo y confiabilidad.

## PARTE 5

1. Metodos para detectar codigo hecho por IA

***R//*** Por lo general el codigo hechon por IA es bastante formal eso podria ser un indicador o herramientas como GPTZERO pueden detectarlo

2. Porque no es posible garantizar al 100% una auditoria

***R//*** En mi caso al usar Flake8 y pasarlo por gptzero me arrojo un positivo debido a que use el linter o porque el codigo estaba bien hecho pese a ser bastante sencillo, por esto no se puede asegurar al 100% la auditoria pues entre un buen programador, que use buenas practicas, y formatee su codigo no hay casi distincion con un codigo generado por IA

3. políticas razonables de uso de IA en educación y calidad

***R//*** El uso de IA no tiene que ser malo pienso que como programador es un gran complemento a la hora de programar solo debe ser usado como un apoyo o ayuda en lugar de ponerlo a hacer todo el codigo, tambien deberia testearse el codigo hecho por IA pues no se tiene certeza de que fue lo que hizo totalmente

