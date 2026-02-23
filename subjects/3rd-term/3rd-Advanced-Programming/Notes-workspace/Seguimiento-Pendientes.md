
# Seguimiento

## Entornos virtuales

1. Creación de entorno virtual

    - `python -m venv entorno-1` en el directorio que contendrá el entorno

2. Activar el entorno, acceder y empezar a usarlo
   - `source mi_entorno/bin/activate`

> [!NOTE]
> Crear un entorno, no es lo mismoo que acceder a el

3. Salir del entorno
   - `deactivate`

## Librerias

- Flask-Restful 
  - `pip install flask-restful`
  - Nos permite montar un servidor con python
  - Framework que permite hacer un apy
  - Comparan flask con django *investigar que estoy haciendo*

### Inicar Flask-Restful desde VM

1. Activar entorno virtual
   - source nombre-entorno/bin/activate

2. Confirmar ip local de la vm
   - `ip a | grep init` Empieza con 192...

3. Ejecutar Flask en modo abierto
   - `flask run --host=0.0.0.0 --port=5000`
   - o python app.py