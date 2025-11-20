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



