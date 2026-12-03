# Libreta de ejercicios
Esta app tiene como objetivo ayudar a llevar un registro de las sesiones de entrenamiento en gimnasios.  
También, si da tiempo, me gustaría implementar un registro de deportistas del gimnasio.  
Voy a usar una base de datos SQLite.
Voy a crear las siguientes vistas (según me dé tiempo serán funcionales o no):
+ Nueva sesión.
+ Última sesión.
+ Ficha de usuario.
+ Elegir usuario.
+ Registrar usuario.
## Diario de desarrollo
### 16/11/2026
He creado la Barra de Inicio y la primera vista de Nueva sesión.
### 17/11/26
He metido los vistas en funciones para conectarlas al botón correspondiente del menú.  
He creado también la base de la vista para buscar entrenamientos. Creo que es más interesante que poder ver simplemente el último entrenamiento porque para qué quieres ver que ejercicios hiciste de pecho ayer si hoy tienes que hacer piernas, por ejemplo.  
### 18/11/26
Tengo muy poco tiempo así que voy a hacer la vista para registrar ususarios.  
He realizado la vista con ayuda de la IA para crear el input de género, preguntarle por el equivalente a un textarea de HTML y controlar el tamaó de las columnas de un Grid.
### 20/11/26
Voy a terminar el resto de vistas.  
Tengo que configurar en la próxima sesión para que los elementos se queden arriba en lugar de hacer un "space around"
### 23/11/26
Hoy he sacado las funciones que creaban las vistas fuera y las importo facilitando así el trabajo.  
Esta idea, que ya tenía en la cabeza, he podido implementarla con lo aprendido en la sesión 8 de clase.  
También he probado a poner un botón rojo aunque los estilos los trabajaré más adelante.  
### 29/11/26
He estado hablando con la IA para usar parametros para enviar información del padre al hijo y señales para enviar información del hijo al padre y he incluido un ejemplo en los formularios de los usuarios.
Esto sienta las bases para el desarrollo de todas las funcionalidades que dependerán del ID del usuario.  
Más tarde he creado el directorio que contendrá todo lo relacionado con la db, donde he creado el .py que la controlara. Dentro de este he hecho la función que define las tablas dentro de la base de datos.  
Para ahorrar tiempo las consultas de la base de datos se las he mandado hacer a DeepSeek, no por desconocimiento sino por ahorrar tiempo.

### 30/11/26
Hoy he completado las funciones para que se guarden los datos de los nuevos usuarios y se cargue la información al mostrar la ficha.  
Para ello le he preguntado a la IA algunas dudas sobre la diferencia entre un diccionario y un objeto y detalles como definir la fecha de un QDateEdit o de un QComboBox.
### 1/12/26
Hoy he implementado las funciones para eliminar usuarios o elegirlos. Un paso relativamente sencillo pero fundamental.  
He tenido que preguntarle a la IA como mostrar mensajes de confirmación y cómo elegir el contenido de una celda en concreto.
### 2/12/26
Lo primero que voy a implementar es una función para las vistas de nuevos entrenamientos, para que puedas añadir tantas series como quieras.  
Lo segundo que he hecho ha sido editar estilos para botones, aunque debo decir que no he quedado muy satisfecho con el resultado.  
He actualizado la función que actualiza la base de datos para que introduzca los ejercicios y la familia de estos.  
He cambiado el QLineEdit de los ejercicios por un menú con opciones desplegables que se actualiza cada vez que cambias de familia. Algunas de las consultas las he hecho con la IA, que también me ha sugerido aplicarl el .clear() al QComboBox.  
### 3/12/26
Hoy he hecho las funciones para que se guarden las series dentro de la vista de nuevas sesiones y database.py.  
Después he creado la función para extraer las series y presentarlas. Para esto además he tenido que preguntarle a la IA por un método para vaciar el contenedor de los resultados.  
Ahora tengo que hacer que la información salga ordenada, darle estilo a todo esto, poner un condicional por si no hay información de ese día.  
Solucionado lo del orden he tocado un poco los estilos aunque falta por trabajarlos. No he podido hacer el condicional por si no hay información.