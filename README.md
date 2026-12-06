# Documentación – Proyecto MiBolsillo

**Repositorio:** [Proyecto_Git_MezaDanielaGuerreroLinderman](https://github.com/danielamq2009-svg/Proyecto_Git_MezaDanielaGuerreroLinderman)  
**Rama de entrega:** main  
**Integrantes:** Daniela Meza Quintero y Linderman Guerrero Ballesteros

## 1. Descripción y objetivo

Desarrollamos MiBolsillo como una primera versión de un programa que permite a los asociados del Fondo de Empleados Unidos registrar sus gastos, consultarlos y conocer cuánto han gastado. Nuestro objetivo fue aplicar el control de versiones y el trabajo colaborativo con Git y GitHub mediante el desarrollo de una aplicación sencilla en Python.

### Funcionalidades

- Registrar un gasto con descripción, categoría y valor.
- Listar los gastos registrados.
- Mostrar la cantidad de gastos y el total acumulado.
- Validar el valor: rechazar números negativos, cero y entradas no numéricas, sin finalizar el programa.
- Salir del menú.

Almacenamos los gastos en una lista en memoria durante la ejecución. El alcance de nuestra versión no incluye la persistencia opcional en gastos.txt; por tanto, los registros no se conservan al cerrar el programa.

## 2. Integrantes y aportes

### Daniela Meza Quintero — Estudiante A, integradora

Creé el repositorio y la estructura inicial del proyecto, incorporé .gitignore y desarrollé el menú base y la función de registro en mi rama feature/registrar-gasto. Me encargué de integrar las ramas en main, resolver el conflicto de fusión y conectar las funciones al menú principal.

### Linderman Guerrero Ballesteros — Estudiante B, colaborador

Cloné el repositorio de nuestro equipo y desarrollé las funciones de listado y cálculo del total en mi rama feature/listar-total. Introduje y revertí el error intencional, modifiqué el título del menú para generar el conflicto y desarrollé la validación en fix/validar-valor. También sincronicé la versión final.

### Trabajo conjunto

Participamos en la sincronización, las pruebas, la eliminación de ramas y la recopilación de evidencias. Organizamos la documentación a partir de nuestras capturas y de la guía del proyecto. En las secciones siguientes utilizamos la primera persona del plural para las actividades compartidas y distinguimos con nuestros nombres las intervenciones individuales.

## 3. Estructura y ejecución

- main.py: Menú principal e integración de funcionalidades.
- registro.py: Registro y validación de los gastos.
- consultas.py: Listado y cálculo del total.
- .gitignore: Exclusiones del control de versiones.
- README.md: Documentación del proyecto.
- evidencias/: Capturas del proceso de desarrollo.

La aplicación se ejecuta desde la carpeta del proyecto con python main.py o python3 main.py, según el entorno.

## 4. Configuración de Git

Utilizamos git config --global para establecer nuestras identidades mediante las propiedades user.name y user.email, y git config --list para consultar la configuración.

**Daniela:** durante mi configuración inicial escribí user.name dos veces; en el segundo intento introduje mi correo en esa propiedad. En el historial posterior figuro como autora de mis commits.

**Linderman:** configuré mi nombre de usuario y correo. En mi captura se visualizan ambos valores y la consulta de configuración.

**Evidencias de configuración (3)**

**Evidencia 01 — Daniela: Configuración inicial en Mac: se observa que el correo se escribió en user.name por error; user.email ya figuraba configurado.**

![Configuración inicial en Mac: se observa que el correo se escribió en user.name por error; user.email ya figuraba configurado.](evidencias/01-configuracion/d01-configuracion-inicial-mac.jpg)

**Evidencia 02 — Daniela: Consulta de configuración y creación de la carpeta MiBolsillo.**

![Consulta de configuración y creación de la carpeta MiBolsillo.](evidencias/01-configuracion/d02-creacion-carpeta-mac.jpg)

**Evidencia 03 — Linderman: Versión de Git, configuración de user.name y user.email y consulta con git config --list.**

![Versión de Git, configuración de user.name y user.email y consulta con git config --list.](evidencias/01-configuracion/l20-configuracion-linderman.png)

## 5. Repositorio local y remoto

**Daniela:** creé la carpeta de trabajo e inicialicé el repositorio local con git init. Vinculé el remoto de nuestro equipo con git remote add origin y publiqué la rama principal con git push -u origin main desde la copia de trabajo definitiva.

**Incidencia inicial:** nuestro repositorio remoto ya tenía un README generado en GitHub, mientras habíamos inicializado la primera carpeta local de forma independiente. Para continuar, trabajamos sobre una clonación de nuestro propio repositorio e incorporamos allí .gitignore y la estructura base. Las capturas de git init y git remote add origin corresponden al primer intento; el push exitoso de .gitignore corresponde a nuestra copia definitiva.

**Inicialización, vinculación y primer push (4)**

**Evidencia 04 — Daniela: Inicialización local con git init y consulta del estado en main.**

![Inicialización local con git init y consulta del estado en main.](evidencias/02-repositorio/d03-git-init.jpg)

**Evidencia 05 — Daniela: Preparación de .gitignore y vinculación inicial con git remote add origin.**

![Preparación de .gitignore y vinculación inicial con git remote add origin.](evidencias/02-repositorio/d04-remote-add-origin.jpg)

**Evidencia 06 — Daniela: Contenido de .gitignore y publicación con git push -u origin main en la copia de trabajo definitiva.**

![Contenido de .gitignore y publicación con git push -u origin main en la copia de trabajo definitiva.](evidencias/02-repositorio/d05-gitignore-primer-push.jpg)

**Evidencia 07 — Daniela: Menú base, archivos Python y push de la estructura inicial.**

![Menú base, archivos Python y push de la estructura inicial.](evidencias/02-repositorio/d06-menu-base-push.jpg)

## 6. Clonación y sincronización

**Daniela:** agregué a Linderman como colaborador de nuestro repositorio en GitHub.

**Linderman:** cloné el repositorio de nuestro equipo mediante git clone.

Durante el desarrollo utilizamos git pull para recibir los cambios, git push para publicar nuestros commits y git status para consultar el estado de las copias locales. También trabajamos con la interfaz Source Control de Visual Studio Code. Nuestras capturas de las etapas posteriores muestran el proceso de sincronización.

**Clonación y repositorio público (4)**

**Evidencia 08 — Linderman: Comando git clone del repositorio de la pareja y recepción de objetos.**

![Comando git clone del repositorio de la pareja y recepción de objetos.](evidencias/03-clonacion/l01-clone-terminal.png)

**Evidencia 09 — Linderman: Clonación, estado limpio e historial de la estructura inicial.**

![Clonación, estado limpio e historial de la estructura inicial.](evidencias/03-clonacion/l02-clone-status-log.png)

**Evidencia 10 — Linderman: Clonación inicial y archivos recibidos en el explorador de VS Code.**

![Clonación inicial y archivos recibidos en el explorador de VS Code.](evidencias/03-clonacion/l19-clone-explorador.png)

**Evidencia 11 — Linderman: Repositorio público en GitHub con archivos iniciales y actividad de la rama de consultas.**

![Repositorio público en GitHub con archivos iniciales y actividad de la rama de consultas.](evidencias/03-clonacion/l05-repositorio-publico.jpeg)

## 7. Ramas y desarrollo de funcionalidades

- main: Responsable principal: Daniela y Linderman; Trabajo: Versión integrada.
- feature/registrar-gasto: Responsable principal: Daniela; Trabajo: Registro de gastos.
- feature/listar-total: Responsable principal: Linderman; Trabajo: Listado y total.
- fix/validar-valor: Responsable principal: Linderman (desarrollo), Daniela (integración); Trabajo: Validación de entradas inválidas.

Creamos nuestras ramas con git branch, cambiamos a ellas mediante git checkout y las publicamos con git push o Publish Branch de VS Code. Trabajamos cada funcionalidad de forma independiente.

**Daniela:** desarrollé registrar\_gasto(gastos) en la rama feature/registrar-gasto. Esta función agrega un diccionario con los datos del gasto a la lista.

**Linderman:** actualicé main, creé feature/listar-total y cambié a ella mediante git checkout. Implementé listar\_gastos(gastos) para recorrer los registros y ver\_total(gastos) para acumular sus valores.

**Creación de ramas y desarrollo (4)**

**Evidencia 12 — Daniela: Cambio a feature/registrar-gasto y comprobación de la rama activa; también se observa un intento con nombre incorrecto.**

![Cambio a feature/registrar-gasto y comprobación de la rama activa; también se observa un intento con nombre incorrecto.](evidencias/04-ramas/d07-checkout-registrar-gasto.jpg)

**Evidencia 13 — Linderman: Actualización de main, creación y cambio a feature/listar-total.**

![Actualización de main, creación y cambio a feature/listar-total.](evidencias/04-ramas/l03-creacion-listar-total.png)

**Evidencia 14 — Daniela: Implementación de registrar_gasto y push de la rama. La terminal muestra los intentos iniciales de ejecución en zsh.**

![Implementación de registrar_gasto y push de la rama. La terminal muestra los intentos iniciales de ejecución en zsh.](evidencias/05-desarrollo/d08-registro-push.jpg)

**Evidencia 15 — Linderman: Función listar_gastos y publicación de cambios en feature/listar-total.**

![Función listar_gastos y publicación de cambios en feature/listar-total.](evidencias/05-desarrollo/l04-listado-gastos-push.jpeg)

## 8. Commits e historial

Utilizamos mensajes descriptivos con tipos como feat, style, fix, test, revert y chore, acompañados de emojis o referencias de emoji. Para la documentación utilizamos el tipo docs. En nuestro gráfico de commits aparecen la implementación del listado, el cálculo del total, el registro de gastos, la personalización del título, la corrección de valores y la integración del menú.

Realizamos los commits de desarrollo desde el panel **Source Control** de Visual Studio Code, utilizando Conventional Commits para seleccionar el tipo de cambio y redactar su descripción, con emojis como complemento visual. Preparamos los cambios antes de confirmar cada commit y los publicamos mediante push. Consultamos nuestro historial en Git Graph y con git log.

- feat: Incorporación de funcionalidades.
- style: Modificación de los títulos del menú.
- fix: Resolución del conflicto y validación de valores.
- test: Introducción del error intencional.
- revert: Reversión del error intencional.
- chore: Configuración del repositorio y exclusiones.
- docs: Documentación del proyecto.

El historial incluye también los mensajes automáticos Initial commit y Merge branch ..., correspondientes a la inicialización en GitHub y a la primera fusión.

## 9. Error intencional y git revert

**Linderman:** en mi rama feature/listar-total introduje intencionalmente un error en el cálculo: utilicé total -= gasto\["valor"\] en lugar de sumar. Mi captura muestra además una línea de impresión incorrecta. Publiqué el cambio de prueba y utilicé git revert para restaurar el comportamiento correcto sin perder el historial.

- Commit de error: 9bc729a.
- Commit publicado después de la reversión: 9648b48.

Identifiqué el commit de prueba en el historial, realicé la reversión mediante git revert y publiqué la corrección con git push. Durante el proceso tuve errores de escritura y apareció un aviso de bloqueo de HEAD. El push posterior muestra el avance desde 9bc729a hasta 9648b48; en mi gráfico se conserva el commit de prueba junto al commit revert. Restauré la operación total += gasto\["valor"\].

**Error publicado y reversión (3)**

**Evidencia 16 — Linderman: Error intencional publicado: resta en lugar de suma; se observa el commit test y el push hasta 9bc729a.**

![Error intencional publicado: resta en lugar de suma; se observa el commit test y el push hasta 9bc729a.](evidencias/06-revert/l06-error-intencional-push.jpeg)

**Evidencia 17 — Linderman: Intentos de git revert, aviso de referencia HEAD y push de 9bc729a a 9648b48; código con suma restaurada.**

![Intentos de git revert, aviso de referencia HEAD y push de 9bc729a a 9648b48; código con suma restaurada.](evidencias/06-revert/l07-revert-push.jpeg)

**Evidencia 18 — Linderman: Publicación del título alternativo; en el gráfico aparecen test y revert.**

![Publicación del título alternativo; en el gráfico aparecen test y revert.](evidencias/07-conflicto/l09-titulo-linderman-push.jpeg)

## 10. Fusión de ramas y resolución del conflicto

Realizamos las fusiones definitivas de las ramas de trabajo hacia main mediante git merge, utilizando Git local y Visual Studio Code.

### 10.1 Primera fusión: registro de gastos

**Daniela:** cambié a main, actualicé la rama y realicé la primera integración con git merge feature/registrar-gasto. En el gráfico quedó registrado un commit de merge y se conservó el título institucional en main. Cerré el editor que había quedado abierto y sincronicé el resultado desde VS Code.

**Primer merge (2)**

**Evidencia 19 — Daniela: Título institucional elegido por Daniela y publicación de su cambio en feature/registrar-gasto.**

![Título institucional elegido por Daniela y publicación de su cambio en feature/registrar-gasto.](evidencias/07-conflicto/d10-titulo-daniela-push.jpg)

**Evidencia 20 — Daniela: Primer merge de feature/registrar-gasto: el gráfico muestra el commit local; el editor quedó abierto y había cambios pendientes de sincronizar.**

![Primer merge de feature/registrar-gasto: el gráfico muestra el commit local; el editor quedó abierto y había cambios pendientes de sincronizar.](evidencias/06-merge/d11-primer-merge.jpg)

### 10.2 Segunda fusión: listar y total

Modificamos la misma línea del título en main.py, cada uno en su propia rama, para generar un conflicto real.

**Daniela:** cambié el título a “MIBOLSILLO - FONDO DE EMPLEADOS UNIDOS” en mi rama. Después de la primera fusión, descargué feature/listar-total, volví a main y ejecuté git merge feature/listar-total tras sincronizar la rama de consultas.

**Linderman:** cambié la misma línea a “MIBOLSILLO - FONDO DE EMPLEADOS SEPARADOS” en mi rama y publiqué el cambio.

El conflicto real presentó estas dos alternativas:

- Current Change — main: MIBOLSILLO - FONDO DE EMPLEADOS UNIDOS
- Incoming Change — feature/listar-total: MIBOLSILLO - FONDO DE EMPLEADOS SEPARADOS

**Opción seleccionada: Accept Current Change.** Elegimos esta opción porque conservaba el nombre institucional indicado en el enunciado. Descartamos **Accept Incoming Change** porque reemplazaba el nombre por “Fondo de Empleados Separados” y **Accept Both Changes** porque mostraría dos títulos contradictorios. Nuestra decisión afectó únicamente la línea del conflicto y conservó el trabajo de Linderman en consultas.py.

**Daniela:** guardé main.py, agregué el archivo resuelto, completé el commit de fusión y publiqué el resultado.

**Linderman:** recibí los cambios mediante pull y comprobé que mi módulo de consultas se había incorporado a main.

**Conflicto antes y después de resolver (5)**

**Evidencia 21 — Linderman: Título alternativo de Linderman y actualización de referencias remotas.**

![Título alternativo de Linderman y actualización de referencias remotas.](evidencias/07-conflicto/l08-titulo-linderman-pull.jpeg)

Véase la **evidencia 18 — Linderman**, presentada anteriormente.

**Evidencia 22 — Daniela: Daniela actualiza main y descarga feature/listar-total, con los commits de Linderman visibles.**

![Daniela actualiza main y descarga feature/listar-total, con los commits de Linderman visibles.](evidencias/06-merge/d12-pull-rama-listar-total.jpg)

**Evidencia 23 — Daniela: Conflicto real de main.py: Current e Incoming y las opciones del editor de VS Code.**

![Conflicto real de main.py: Current e Incoming y las opciones del editor de VS Code.](evidencias/07-conflicto/d13-conflicto-real.jpg)

**Evidencia 24 — Daniela: Título institucional conservado, consultas.py incorporado y push del commit de resolución.**

![Título institucional conservado, consultas.py incorporado y push del commit de resolución.](evidencias/07-conflicto/d14-resolucion-push.jpg)

**Evidencia 25 — Linderman: Pull de Linderman después de la resolución; incorpora consultas.py y conserva el título institucional.**

![Pull de Linderman después de la resolución; incorpora consultas.py y conserva el título institucional.](evidencias/07-conflicto/l10-pull-resolucion.jpeg)

## 11. Integración del menú y validación final

**Daniela:** conecté las tres funciones al menú mediante las importaciones de registro.py y consultas.py. Inicialicé la lista gastos antes del ciclo del menú para conservar los registros durante la sesión. Cada opción llama a su función correspondiente y la opción 4 termina la ejecución.

**Linderman:** recibí la integración mediante pull, con las funciones de registro y consultas ya conectadas al menú.

**Integración, ejecución y sincronización (2)**

**Evidencia 26 — Daniela: Integración de funciones, ejecución en consola con total de $200000.00 y publicación del cambio.**

![Integración de funciones, ejecución en consola con total de $200000.00 y publicación del cambio.](evidencias/08-integracion/d15-menu-integrado-prueba-push.jpg)

**Evidencia 27 — Linderman: Pull de la integración del menú principal, con las funciones importadas.**

![Pull de la integración del menú principal, con las funciones importadas.](evidencias/08-integracion/l11-pull-menu-integrado.jpeg)

### 11.1 Rama de corrección

**Linderman:** creé la rama de corrección a partir de main actualizado mediante git branch fix/validar-valor y cambié a ella con git checkout fix/validar-valor. Desarrollé la validación para solicitar nuevamente el valor cuando no pueda convertirse a un número o sea menor o igual a cero. Utilicé un ciclo de solicitud de entrada, el tratamiento de ValueError y la comprobación de un valor positivo. Publiqué la rama con git push -u origin fix/validar-valor.

**Daniela:** descargué la rama y la integré mediante git merge fix/validar-valor. La terminal muestra una fusión **Fast-forward**: main avanzó al commit de corrección sin crear un commit de merge adicional.

Finalmente, sincronizamos nuestras copias con la versión integrada.

**Creación, publicación, merge y versión final (6)**

**Evidencia 28 — Linderman: Creación y cambio a fix/validar-valor antes de modificar el registro.**

![Creación y cambio a fix/validar-valor antes de modificar el registro.](evidencias/09-validacion/l12-creacion-rama-fix.jpeg)

**Evidencia 29 — Linderman: Commit de validación en el gráfico y git push -u origin fix/validar-valor.**

![Commit de validación en el gráfico y git push -u origin fix/validar-valor.](evidencias/09-validacion/l13-publicacion-rama-fix.jpeg)

**Evidencia 30 — Daniela: Descarga y merge de fix/validar-valor en main mediante fast-forward.**

![Descarga y merge de fix/validar-valor en main mediante fast-forward.](evidencias/09-validacion/d16-merge-fix-fast-forward.jpg)

**Evidencia 31 — Daniela: Historial con la validación, integración y resolución del conflicto; main y origin/main apuntan al mismo commit.**

![Historial con la validación, integración y resolución del conflicto; main y origin/main apuntan al mismo commit.](evidencias/09-validacion/d17-historial-final-daniela.jpg)

**Evidencia 32 — Linderman: Actualización de main con la validación mediante fast-forward.**

![Actualización de main con la validación mediante fast-forward.](evidencias/09-validacion/l14-pull-version-final.jpeg)

**Evidencia 33 — Linderman: Historial final: commit de validación y commits de integración y resolución del conflicto.**

![Historial final: commit de validación y commits de integración y resolución del conflicto.](evidencias/09-validacion/l15-historial-final-linderman.jpeg)

## 12. Eliminación de ramas

Después de integrar las funcionalidades, eliminamos nuestras ramas de trabajo desde main, donde se conservaron los cambios fusionados. Consultamos la lista de ramas mediante git branch.

**Daniela:** eliminé las tres ramas locales requeridas y utilicé la opción **Git: Delete Remote Branch** de Visual Studio Code para la eliminación remota. En mi captura todavía aparece una rama local adicional llamada checkout.

**Linderman:** eliminé mis ramas locales feature/listar-total y fix/validar-valor. En mi comprobación final aparece únicamente main.

**Eliminación local y remota (4)**

**Evidencia 34 — Daniela: Eliminación local de las tres ramas requeridas. Aún figura una rama adicional llamada checkout.**

![Eliminación local de las tres ramas requeridas. Aún figura una rama adicional llamada checkout.](evidencias/10-eliminacion/d18-eliminacion-local-daniela.jpg)

**Evidencia 35 — Daniela: Selector de VS Code para eliminar la rama remota feature/registrar-gasto; se observa también el menú integrado.**

![Selector de VS Code para eliminar la rama remota feature/registrar-gasto; se observa también el menú integrado.](evidencias/10-eliminacion/d19-eliminacion-remota-vscode.jpg)

**Evidencia 36 — Linderman: Eliminación local de feature/listar-total y fix/validar-valor.**

![Eliminación local de feature/listar-total y fix/validar-valor.](evidencias/10-eliminacion/l16-eliminacion-local-linderman.jpeg)

**Evidencia 37 — Linderman: Verificación de ramas locales: solamente main.**

![Verificación de ramas locales: solamente main.](evidencias/10-eliminacion/l17-verificacion-rama-main.jpeg)

## 13. Uso de .gitignore

Incorporamos el archivo .gitignore al inicio de nuestro historial definitivo. En su configuración final, el archivo incluye:

- \_\_pycache\_\_/, \*.pyc: Caché y archivos compilados de Python.
- venv/, .venv/, env/: Entornos virtuales.
- \*.tmp, \*.log: Archivos temporales y registros.
- .env: Variables de entorno.

**Daniela:** incorporé las reglas de exclusión al repositorio. Inicialmente incluimos gastos.txt entre los archivos ignorados. Al finalizar el proyecto, eliminé esa línea del .gitignore porque decidimos no implementar la persistencia de gastos en un archivo de texto. Conservamos las demás reglas de exclusión.

**Linderman:** comprobé su funcionamiento creando el archivo temporal prueba.tmp y consultando git status. En mi evidencia final el árbol de trabajo aparece limpio. Con estas exclusiones mantenemos los archivos temporales y la caché de Python fuera del control de versiones.

**Configuración y prueba de exclusiones (1)**

Véase la **evidencia 06 — Daniela**, presentada anteriormente.

**Evidencia 38 — Linderman: Reglas de .gitignore, archivo de prueba y estado final limpio tras ajustar/revisar la prueba.**

![Reglas de .gitignore, archivo de prueba y estado final limpio tras ajustar/revisar la prueba.](evidencias/11-gitignore/l18-prueba-archivo-temporal.jpeg)

**Evidencia 39 — Daniela: Configuración final de .gitignore después de eliminar la exclusión de gastos.txt.**

![Configuración final de .gitignore después de eliminar la exclusión de gastos.txt.](evidencias/11-gitignore/d20-retiro-exclusion-gastos.png)

## 14. Pruebas del programa

**Daniela:** durante la integración del menú ejecuté el programa y registré en una captura el cálculo del total y la finalización normal.

**Linderman:** posteriormente incorporé la validación de entradas mediante la rama de corrección. En la descripción de las pruebas distinguimos los resultados de ejecución capturados del comportamiento funcional de la validación.

- Cálculo del total: La ejecución capturada muestra un total de $200.000,00.
- Menú principal: Se visualizan las cuatro opciones de la aplicación.
- Salida: La opción 4 finaliza la ejecución con el mensaje de despedida.
- Validación de valores: La corrección incorporada a main está destinada a rechazar valores negativos, cero y entradas no numéricas.

Véase la **evidencia 26 — Daniela**, presentada anteriormente.

## 15. Comandos y herramientas de Git utilizados

- git --version: Consultar la versión instalada.
- git config --global user.name / user.email: Configurar la identidad de los commits.
- git config --list: Consultar la configuración.
- git init: Inicializar un repositorio local.
- git remote add origin URL: Vincular el remoto.
- git clone URL: Obtener una copia local del repositorio remoto.
- git status: Consultar rama y estado de los archivos.
- git add archivo / git add .: Preparar cambios para el commit.
- Commit — Source Control / Conventional Commits: Registrar los cambios preparados desde Visual Studio Code.
- git push -u origin rama: Publicar y establecer el seguimiento de la rama remota.
- git push: Publicar commits locales.
- git pull: Traer e integrar cambios remotos.
- git branch / git branch nombre: Listar o crear ramas locales.
- git checkout rama: Cambiar de rama.
- git merge rama: Integrar cambios de otra rama en la rama actual.
- git log: Consultar el historial de commits.
- git revert HASH: Crear un commit que deshace otro commit.
- Git: Delete Branch / Git: Delete Remote Branch: Eliminar las ramas locales y remotas desde Visual Studio Code.

También utilizamos las opciones gráficas de VS Code para preparar commits, publicar y sincronizar ramas, resolver el conflicto y eliminar ramas remotas.
