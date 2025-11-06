
# Tarea

## Objetivo

Implementar las operaciones de división y multiplicación en backpropagation.

## Instrucciones

Debes completar todas las **funciones** que tienen el comentario `#@TODO` en los siguientes archivos:

* `src/backpropagation/valor.py`

Para verificar si tu código es correcto, puedes escribir en la terminal el siguiente comando:

```bash
pytest
```

Esto mostrará el total de tests correctos/incorrectos de tus cambios.

### Archivos que NO debes de modificar

<u>No debes modificar</u> ninguno de los archivos en las siguientes carpetas:
- `tests`.
- `.github`.

Si intentas modificar cualquier archivo de la carpetas antes mencionadas e intentas subir dichos cambios al repositorio, el sistema marcará tus cambios y se generará un reporte del incidente como un **posible intento de trampa**.

## Recomendaciones si deseas trabajar el código localmente y NO en línea

Por defecto, cada proyecto tiene habilitada la opción para trabajar totalmente en **línea** mediante el editor de *Codespaces* de *GitHub*, el cual básicamente es un editor de *Visual Studio Code* en línea.

Si deseas trabajar tu proyecto **localmente** (el código está en tu máquina en lugar de la nube), es recomendable que uses una de las siguientes estrategias:

* Usar un contenedor de Docker con Visual Studio Code mediante la extensión *Dev Containers* (esta es mi recomendación principal).
* Usar un entorno virtual de Python (requiere un poco más de trabajo, pero puedes usar el editor de tu preferencia en lugar de Visual Studio Code).

En las siguientes secciones se explican brevemente dichas estrategias.

### Usar un contenedor de Docker con Visual Studio Code mediante la extensión *Dev Containers*

Para esta configuración local, es necesario que tengas conocimientos básicos de **Git** y **Docker** (previamente debes haber instalado Git y Docker).

En resumen, debes hacer lo siguiente:

1. Clonar el repositorio de la tarea (el repositorio se agrega automáticamente a tus repositorios de GitHub cuando aceptas la asignación de dicha tarea).

2. En Visual Studio Code, instalar la extensión *Dev Containers* de Microsoft.

3. Abrir la carpeta del repositorio de la tarea.

4. Abrir la paleta de comandos (`Ctrl+Shift+P` en Windows y `Cmd+Shift+P` en Mac) y seleccionar la opción `Dev Containers: Reopen in Container`. Esto hará que VS Code construya un contenedor de acuerdo con la configuración del archivo `.devcontainer/devcontainer.json`.

5. VS Code volverá a abrir tu proyecto, pero ahora todo tu entorno de desarrollo estará **aislado** dentro del contenedor (no necesitas crear un entorno virtual). El contenedor ya contiene todas las dependencias necesarias para comenzar a trabajar.

   Al cerrar VS Code, se desconecta del contenedor.

De aquí en adelante, para abrir tu proyecto sobre el contenedor, basta repetir los pasos del **3** en adelante.

### Usar un entorno virtual de Python

Para esta configuración local, es necesario que tengas conocimientos básicos de **Git** y de entornos virtuales de Python (previamente debes haber instalado Git y Python).

En resumen, para trabajar localmente, debes hacer lo siguiente:

1. Clonar el repositorio de la tarea (el repositorio se agrega automáticamente a tus repositorios cuando aceptas la asignación de dicha tarea).

2. Crear un entorno virtual de Python y activarlo. Típicamente, eso se puede hacer mediante las siguientes instrucciones:

    ```bash
    python -m venv .venv
    ```

    Una vez creado el entorno virtual, debes activarlo de acuerdo con tu sistema operativo:

    - 2.1 **En Windows**. Ejecutar en la terminal:

        ```bash
        .venv\Scripts\activate
        ```

    - 2.2 **macOS / Linux**. Ejecutar en la terminal:

        ```bash
        source .venv/bin/activate
        ```

3. Una vez activado tu entorno, instala las dependencias que requiere el código mediante el siguiente comando:

    ```bash
    pip install -r requirements.txt
    ```

Una vez realizados estos pasos, puedes utilizar tu editor de código de preferencia (tu editor debe ser capáz de detectar y activar el entorno virtual que se construyó en el paso 2)