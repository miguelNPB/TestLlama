from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

# se crea API
app = FastAPI(title="Prueba Llamafiles Guidance")

# estructura de json de entrada, pide un campo prompt que es un string
class Query(BaseModel):
    prompt: str

# endpoint principal
@app.post("/ask")
async def ask_llamafile(query: Query):
    try:
        endpoint = "http://localhost:8080/completion"

        # Envia el prompt al Llamafile vía HTTP
        async with httpx.AsyncClient() as client:
            response = await client.post(endpoint, json={
                "prompt": query.prompt
            })
        
        response.raise_for_status()
        data = response.json()

        return {"answer": data.get("text", "")}

    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
