# primer_momento

## Tecnologías y dependencias

- Python 3.10 o superior para ejecutar el código, que utiliza `match` (disponible desde Python 3.10). El repositorio no especifica una versión mínima de Python para todas las dependencias; `pip` comprobará si las versiones fijadas son compatibles con tu instalación.
- `pip` para instalar las dependencias enumeradas en [`requirements.txt`](requirements.txt).

El programa principal solo importa funcionalidades de Python y no utiliza directamente los paquetes listados en `requirements.txt`. Ese archivo fija versiones de paquetes de terceros, entre ellos Matplotlib, NumPy, pandas y Requests.

## Requisitos previos

- Python 3.10 o superior instalado y disponible desde la terminal. Para instalar todas las dependencias fijadas, utiliza una versión compatible con ellas.
- Git para clonar el repositorio.
- Conexión a Internet para clonar e instalar paquetes.

Comprueba la instalación de Python:

```shell
python --version
```

En Linux o macOS puede que el comando disponible sea `python3`:

```shell
python3 --version
```

En Windows, instala Python desde [python.org](https://www.python.org/downloads/) y habilita la opción para agregar Python al `PATH` durante la instalación. En macOS y Linux, utiliza el instalador o gestor de paquetes apropiado para tu sistema.

## Clonar el repositorio

```shell
git clone https://github.com/estefani07-crypto/primer_momento.git
cd primer_momento
```

## Crear y activar el entorno virtual

Desde la carpeta del proyecto, crea el entorno virtual:

```shell
python -m venv venv
```

En Linux o macOS, si utilizaste `python3` para crear el entorno, sustituye `python` por `python3`.

Actívalo según tu sistema:

**Windows — CMD**

```bat
venv\Scripts\activate.bat
```

**Windows — PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

Si PowerShell impide la activación por la política de ejecución, permite scripts solo para la sesión actual y vuelve a activarlo:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

**Linux o macOS**

```shell
source venv/bin/activate
```

Con el entorno activo, la terminal suele mostrar `(venv)` al inicio de la línea.

## Instalar dependencias

Con el entorno virtual activado, instala las versiones indicadas por el proyecto:

```shell
python -m pip install -r requirements.txt
```

El archivo de dependencias existe en la raíz del repositorio. Aunque estos paquetes no son importados por el programa principal, se incluyen aquí para reproducir el conjunto de dependencias declarado por el proyecto.

## Variables de entorno y base de datos

El repositorio no define archivos de variables de entorno ni requiere configurarlas para ejecutar la aplicación. Tampoco configura ni utiliza una base de datos.

## Ejecutar la aplicación

Desde la raíz del repositorio y con Python 3.10 o superior:

```shell
python src/gastos_personales.py
```

En Linux o macOS, si el comando de Python de tu sistema es `python3`, ejecuta:

```shell
python3 src/gastos_personales.py
```

Sigue las opciones del menú. Para registrar un gasto, introduce un nombre y un valor numérico; para terminar, selecciona `4`.

## Estructura del proyecto

```text
primer_momento/
├── README.md
├── requirements.txt
└── src/
    └── gastos_personales.py
```

- `src/gastos_personales.py`: archivo Python principal que se ejecuta según las instrucciones anteriores.
- `requirements.txt`: enumera las dependencias de Python con versiones fijadas.
- `README.md`: instrucciones y documentación del proyecto.

El entorno `venv/` se crea localmente al seguir los pasos de instalación; no forma parte del código de la aplicación.

## Solución de errores frecuentes

- **`python` no se reconoce o no se encuentra:** comprueba que Python esté instalado y agregado al `PATH`. En Linux o macOS, prueba `python3` en los comandos.
- **La versión de Python es anterior a 3.10 o aparece un error de sintaxis en `match`:** instala Python 3.10 o superior y vuelve a ejecutar el comando con esa versión. Si `pip install -r requirements.txt` informa que una dependencia no es compatible, utiliza una versión de Python compatible con los paquetes fijados.
- **No se encuentra `requirements.txt`:** ejecuta los comandos desde la carpeta raíz `primer_momento`, no desde `src`.
- **PowerShell bloquea `Activate.ps1`:** usa el comando de `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` indicado arriba, o activa el entorno desde CMD.
- **Al introducir el valor del gasto se produce un error:** el programa espera un número que pueda convertirse a decimal; introduce el valor como número, por ejemplo `12500` o `12500.50`.
- **Los gastos ya no aparecen después de cerrar el programa:** es el comportamiento actual; los datos se mantienen solo en memoria durante la sesión.

## Autores y colaboradores

El repositorio no incluye información de autoría o colaboradores en sus archivos de proyecto.
