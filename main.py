import os
import json
import glob
import re
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import StreamingResponse, HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

# --- CONFIGURACIÓN INICIAL ---
load_dotenv()
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

OUTPUT_DIR = "./resultado_proyecto"
AGENTS_DIR = "./agents"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ESTADO GLOBAL DEL PIPELINE
pipeline_state = {
    "current_agent_index": 0,
    "agents": [],
    "context": "",
    "status": "idle", # idle, waiting_approval, processing, finished
    "current_output": None, # Lo que acaba de generar el agente para que lo revises
    "api_key": os.getenv("DEEPSEEK_API_KEY")
}

# --- MODELOS DE DATOS ---
class ActionRequest(BaseModel):
    action: str  # "approve", "retry"
    modified_output: str = None # Por si editas el código a mano antes de aprobar
    new_api_key: str = None     # Para cambiar la llave al vuelo

# --- FUNCIONES DE CARGA Y EJECUCIÓN ---

def load_agents():
    # (Tu función de carga de agentes .md se mantiene igual, aquí resumida)
    files = sorted(glob.glob(os.path.join(AGENTS_DIR, "*.md")))
    loaded = []
    for idx, fpath in enumerate(files):
        with open(fpath, "r", encoding="utf-8") as f:
            loaded.append({
                "id": idx, 
                "name": os.path.basename(fpath).replace(".md", ""), 
                "content": f.read()
            })
    return loaded

def get_client():
    return OpenAI(api_key=pipeline_state["api_key"], base_url="https://api.deepseek.com")

def save_file_from_json(json_content):
    try:
        data = json.loads(json_content)
        files = data if isinstance(data, list) else [data]
        logs = []
        for fitem in files:
            path = os.path.join(OUTPUT_DIR, fitem.get("filename", "unknown.txt"))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(fitem.get("content", ""))
            logs.append(f"💾 Guardado: {fitem.get('filename')}")
        return "\n".join(logs)
    except:
        return "⚠️ Error guardando archivos físicos."

# --- RUTAS DE LA API DE CONTROL ---

@app.get("/")
async def index():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.post("/start")
async def start_pipeline(request: Request):
    body = await request.json()
    briefing = body.get("briefing")
    
    pipeline_state["agents"] = load_agents()
    pipeline_state["current_agent_index"] = 0
    pipeline_state["context"] = briefing
    pipeline_state["status"] = "processing"
    
    return {"msg": "Pipeline iniciado", "total_agents": len(pipeline_state["agents"])}

@app.post("/process_step")
async def process_step():
    """Ejecuta SOLAMENTE el agente actual y pausa."""
    idx = pipeline_state["current_agent_index"]
    agents = pipeline_state["agents"]
    
    if idx >= len(agents):
        pipeline_state["status"] = "finished"
        return {"status": "finished"}

    agent = agents[idx]
    client = get_client()
    
    # Prompt técnico (Igual que antes)
    system_prompt = f"""
    {agent['content']}
    REGLA: Devuelve SOLO JSON válido con formato {{ "filename": "...", "content": "..." }}.
    """
    
    try:
        response = client.chat.completions.create(
            model="deepseek-coder",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"CONTEXTO ACUMULADO:\n{pipeline_state['context']}"}
            ],
            temperature=0.2,
            response_format={ "type": "json_object" }
        )
        raw_output = response.choices[0].message.content
        
        # GUARDAMOS TEMPORALMENTE (No escribimos en disco hasta aprobar)
        pipeline_state["current_output"] = raw_output
        pipeline_state["status"] = "waiting_approval"
        
        return {
            "status": "waiting_approval",
            "agent": agent["name"],
            "output": raw_output # Enviamos al frontend para revisar
        }
        
    except Exception as e:
        return {"status": "error", "msg": str(e)}

@app.post("/action")
async def human_action(req: ActionRequest):
    """Maneja Aprobar o Reintentar"""
    
    if req.action == "approve":
        # 1. Si el usuario editó el código en el dashboard, usamos esa versión
        final_content = req.modified_output if req.modified_output else pipeline_state["current_output"]
        
        # 2. Escribimos en disco REALMENTE
        log_msg = save_file_from_json(final_content)
        
        # 3. Actualizamos contexto y avanzamos
        pipeline_state["context"] += f"\n\n--- SALIDA AGENTE {pipeline_state['current_agent_index']} ---\n{final_content}"
        pipeline_state["current_agent_index"] += 1
        pipeline_state["status"] = "processing"
        pipeline_state["current_output"] = None
        
        return {"msg": "Aprobado", "logs": log_msg, "next_step": True}

    elif req.action == "retry":
        # Solo cambiamos la API Key si nos dieron una nueva
        if req.new_api_key:
            pipeline_state["api_key"] = req.new_api_key
            print(f"🔑 API Key actualizada para el reintento.")
            
        # No avanzamos el índice, el frontend volverá a llamar a /process_step
        pipeline_state["status"] = "processing" 
        return {"msg": "Reintentando...", "next_step": False}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)