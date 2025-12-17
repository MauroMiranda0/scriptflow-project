import os
import json
import glob
import re
import shutil
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

OUTPUT_DIR = "./resultado_proyecto"
AGENTS_DIR = "./agents"
LOGS_DIR = "./_logs"

for d in [OUTPUT_DIR, AGENTS_DIR, LOGS_DIR]:
    os.makedirs(d, exist_ok=True)

# PROMPT MAESTRO
BRIEFING_PROMPT = """
Actúa como un Consultor Senior de Proyectos.
Tu objetivo: Transformar notas crudas en un BRIEFING DE PROYECTO ESTRUCTURADO (Markdown).
Estructura obligatoria:
# Briefing de Propuesta de Proyecto
## 1. Cliente y Objetivo
## 2. Visión Visual
## 3. Requerimientos Funcionales
## 4. Stack Tecnológico Sugerido
## 5. Riesgos y Supuestos
(Rellena todo profesionalmente basado en las notas)
FIN.
"""

pipeline_state = {
    "current_agent_index": 0,
    "agents": [],
    "context": "",
    "status": "idle",
    "api_key": os.getenv("DEEPSEEK_API_KEY")
}

class ActionRequest(BaseModel):
    action: str # "approve", "retry", "confirm_briefing"
    modified_json: str = None
    markdown_content: str = None # Usado para el briefing y logs
    new_api_key: str = None

# --- FUNCIONES ---
def load_agents():
    files = glob.glob(os.path.join(AGENTS_DIR, "*.md"))
    def get_num(f):
        m = re.search(r'(\d+)', os.path.basename(f))
        return int(m.group(1)) if m else 999
    files.sort(key=get_num)
    loaded = []
    for idx, f in enumerate(files):
        with open(f, "r", encoding="utf-8") as file:
            name = os.path.basename(f).replace(".md", "").replace("_", " ").title()
            loaded.append({"id": idx, "name": name, "content": file.read()})
    return loaded

def generate_briefing(notes):
    client = OpenAI(api_key=pipeline_state["api_key"], base_url="https://api.deepseek.com")
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "system", "content": BRIEFING_PROMPT}, {"role": "user", "content": notes}],
        temperature=0.3
    )
    return resp.choices[0].message.content

def save_files(json_data, md_content, idx, name):
    logs = []
    # Archivos Proyecto
    files = json_data if isinstance(json_data, list) else [json_data]
    for item in files:
        if item.get("filename") and item.get("content"):
            path = os.path.join(OUTPUT_DIR, item["filename"])
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f: f.write(item["content"])
            logs.append(f"✅ {item['filename']}")
    
    # Logs
    safe_name = f"{idx+1:02d}_{name.replace(' ', '_')}"
    with open(os.path.join(LOGS_DIR, f"{safe_name}.json"), "w", encoding="utf-8") as f:
        json.dump(json_data, f, indent=2)
    with open(os.path.join(LOGS_DIR, f"{safe_name}.md"), "w", encoding="utf-8") as f:
        f.write(md_content or "")
    
    return logs

# --- ENDPOINTS ---
@app.get("/")
async def index(): 
    # Agregamos encoding="utf-8" para que Windows entienda los emojis
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.post("/start")
async def start_pipeline(request: Request):
    """Genera el borrador del briefing, pero NO inicia agentes aún."""
    body = await request.json()
    raw_briefing = body.get("briefing", "")
    
    if os.path.exists(LOGS_DIR): shutil.rmtree(LOGS_DIR)
    os.makedirs(LOGS_DIR, exist_ok=True)

    # Generar borrador
    draft_briefing = generate_briefing(raw_briefing)
    
    # Cargar lista de agentes (para mostrar en UI)
    pipeline_state["agents"] = load_agents()
    
    return {
        "msg": "Borrador generado", 
        "draft_briefing": draft_briefing,
        "total_agents": len(pipeline_state["agents"])
    }

@app.post("/process_step")
async def process_step():
    idx = pipeline_state["current_agent_index"]
    agents = pipeline_state["agents"]
    
    if idx >= len(agents): return {"status": "finished"}

    agent = agents[idx]
    sys_prompt = f"{agent['content']}\n\nOUTPUT: JSON STRICT {{'filename':..., 'content':...}}"
    
    try:
        client = OpenAI(api_key=pipeline_state["api_key"], base_url="https://api.deepseek.com")
        resp = client.chat.completions.create(
            model="deepseek-coder",
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": f"BRIEFING:\n{pipeline_state['context']}"}
            ],
            temperature=0.1
        )
        return {"status": "waiting_approval", "agent": agent["name"], "output": resp.choices[0].message.content}
    except Exception as e:
        return {"status": "error", "msg": str(e)}

@app.post("/action")
async def human_action(req: ActionRequest):
    # CASO ESPECIAL: Confirmar Briefing (Paso 0)
    if req.action == "confirm_briefing":
        pipeline_state["context"] = req.markdown_content # Guardamos el briefing editado como contexto maestro
        pipeline_state["current_agent_index"] = 0
        
        # Guardar log
        with open(os.path.join(LOGS_DIR, "00_Briefing_Master.md"), "w", encoding="utf-8") as f:
            f.write(req.markdown_content)
            
        return {"success": True, "msg": "Briefing Aprobado. Iniciando Agente 1."}

    # CASO NORMAL: Aprobar Agente
    elif req.action == "approve":
        idx = pipeline_state["current_agent_index"]
        try:
            data = json.loads(req.modified_json)
        except: return {"success": False, "msg": "JSON inválido"}
        
        logs = save_files(data, req.markdown_content, idx, pipeline_state["agents"][idx]["name"])
        pipeline_state["context"] += f"\n\n--- OUTPUT {idx+1} ---\n{req.markdown_content}"
        pipeline_state["current_agent_index"] += 1
        return {"success": True, "logs": logs, "next_step": True}

    elif req.action == "retry":
        if req.new_api_key: pipeline_state["api_key"] = req.new_api_key
        return {"success": True}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)