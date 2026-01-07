# Para usar uvicorn

Se instala de la siguiente manera:

```sh
pip install "uvicorn[standard]"
```

Luego aplico aplico el siguiente comando y lo que hara es que se comenzara a ejecutar como en simultaneo y creara como una pagina en localhost:8000 donde usaremos los endpoints para ver los resultados.

```sh
uvicorn main:app --reload
```
