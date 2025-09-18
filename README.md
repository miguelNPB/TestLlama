1- Descargar modelo .llamafiles, meterlo en la carpeta ```llamaModel```
https://github.com/Mozilla-Ocho/llamafile (he probado el de ejemplo)


2- Instalar dependencias
```pip install guidance fastapi httpx```

3- Darle a run.bat o ejecutar los dos siguientes comandos en dos cmd distnitos.  
Esto ejecuta el llamafiles en modo server y luego ejecuta nuestro servidor API con FastAPI.

```<nombre_modelo>.llamafile --nobrowser```  

 ```uvicorn main:app --reload --host 0.0.0.0 --port 8000```

