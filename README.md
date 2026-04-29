# AUTOMATION TEST RUNNER
Ejecuta pruebas funcionales automatizadas en aplicaciones Web y Mobile .

El proyecto ejecuta una prueba a través de la línea de comandos, la cual llama al script que contiene los pasos (casos de prueba) para ejecutar la prueba.

Se debe escribir el comando con la información necesaria para ejecutar la prueba:

 > `python main.py run_test -tn <test_name>`


Donde:

* _test_name_: es el nombre de la prueba a ejecutar.
* Podemos listar varias pruebas separadas por comas para ejecutarlas.

Las pruebas utilizan el enfoque TDD (Test Driven Development) para realizar la automatización. 

Con librería unittest que viene en la librería estándar de Python, se crean los casos de prueba para realizar la automatización.

El proyecto crea una serie de archivos que contiene la información acerca de la prueba:

* Un archivo log que contiene el registro de la prueba.
* Un archivo HTML con los resultados, incluidas imagenes como pruebas de cada paso realizado.

## Requisitos previos para ejecutar la prueba.

Los siguientes archivos contienen información para ejecutar la prueba y son necesarios para que pueda realizarse:

### ./test_approach/tdd/<nombre_de_la_prueba>.json

Contiene la información necesaria de la prueba con los datos de iniciales:

```
{
    "test_id": "0001",
    "test_name": "test_name",
    "test_creation_date": "2025-04-01 17:41:00",
    "test_device": "Device",
    "test_os": "OS",
    "test_app": "Web",
    "test_web_browser": "browser",
    "test_web_url": "https://ejemplo_de_url.com/",
    "test_steps" : [
        {
            "step" : 1,
            "action" : "Abrir el navegador y ingresar en el sitio web",
            "result" : "Se muestra la página de inicio del sitio web"
        },
        ...
    ]
}
```

### ./test_info/locators/<nombre_de_la_prueba>_locators.py

Contiene la información necesaria de los elementos que existen en la sitio web. Los elementos se llaman en la prueba. El contenido de este depende del desarrollador y de como busca los elementos.

```
class TestLocators(Enum):
    NOMBRE_DEL_ELEMENTO = (<FORMA_DE_SELECCION>, <ELEMENTO>)
```

### ./test_info/test_data/<nombre_de_la_prueba>.json

Contiene los datos que pueda necesitar la prueba como información para llenar en formularios, inputs, checkboxes u otros elementos que tenga el sitio web.

```
{
    "first_name": "First Nema",
    "last_name": "Lasts Names",
    "job_title": "Job Title",
    "education": "Bachelor",
    "gender": "male",
    "experience": "2-4",
    "date": "04/04/25"
}
```

## Ejecutar pruebas en dispositivos moviles.

Para poder ejecutar pruebas es necesario crear un archivo del tipo json con las variables necesarias que la librería solicita.

Se ejecuta de la misma forma y tiene la misma estructura que una prueba de aplicación web.

### ./test_info/test_info/mobile_capabilities/<nombre_de_la_prueba>.json

De acuerdo a la documentación oficial de la librería utilizada (Appium), se crea el archivo con los siguientes campos:

Para dispositivos con OS Android, la configuración mínima es:

```
{
    "test_appium_url": "http://localhost:4723",
    "capabilities": {
        "platformName": "Android",
        "automationName": "uiautomator2",
        "deviceName": "",
        "appPackage": "com.android.settings",
        "appActivity": ".Settings",
        "language": "",
        "locale": ""
    }    
}
```

