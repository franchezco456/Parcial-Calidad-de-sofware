# Ejecucion del PipeLine

1. **Activación** : Se ejecuta automáticamente al hacer push o pull_request a la rama main.

2. **Checkout** : Obtiene el código del repositorio para trabajar sobre él.

3. **Configuración de Python** : Instala la versión 3.10 para correr el proyecto y las herramientas.

4. **Instalación de dependencias** : Actualiza pip e instala flake8, pytest y pytest-cov (y requirements.txt si existe).

5. **Linter (flake8)** : Revisa el código y marca errores críticos; si hay errores el flujo se detiene.

6. **Build** : Compila a bytecode (compileall) para detectar problemas de sintaxis antes de probar.

7. **Pruebas con cobertura** : Ejecuta pytest midiendo cobertura sobre src y exige mínimo 80%; si fallan tests o baja la cobertura se corta el workflow.

8. **Resultado final** : Si todas las etapas pasan el pipeline termina correcto; cualquier fallo interrumpe el proceso.


# Nektos/act

***Que hace?***

***R//*** Nektos/Act interpreta mis workflows de github y los corre en contenedores de docker, simulando un push o pull request para ejecutar mis test o detectar los errores incluso antes de subirlos al repositorio, volviendolo una alternativa rapida y eficiente 

***Requsitos***

***R//*** Se necesita tener el docker instalado y act (no pide casi nada lo dificil es configurarlo :D, aunque en el propio github actions hay buenos ejemplos ) 

***Comando para ejecutar el workflow localmente?***

```
act push
```

# Validacion y Logs
En la carpeta capturas adjunte imagenes para sustentar las siguientes respuestas

***Como identificar los fallos de linter***

***R//*** Si mi step de linter falla en el sabre que hubo problemas y linter te señala los tipos de erroes que pudiste tener con codigos por ejemplo la **E** para errores de estilo

***Como Identificar los fallos en las pruebas***

***R//*** Si mi step de test falla en el sabre que hubo problemas y me señala en que test no paso, el resultado esperado y el que obtuve

***Como identificar fallos de covertura***

***R//*** Si la covertura de los test que tuvo el proyecto es menor a la especificada (En mi caso es de 80%) fallara y indicara que no se obtuvo la covertura suficiente



