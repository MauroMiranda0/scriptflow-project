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

# --- CONFIGURACIÓN ---
load_dotenv()
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

OUTPUT_DIR = "./resultado_proyecto"
AGENTS_DIR = "./agents"
LOGS_DIR = "./_logs" # Nueva carpeta para guardar los .json y .md de evidencia

# Asegurar directorios
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(AGENTS_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)

# ESTADO GLOBAL
pipeline_state = {
    "current_agent_index": 0,
    "agents": [],
    "context": "",
    "status": "idle",
    "current_output": None, 
    "api_key": os.getenv("DEEPSEEK_API_KEY")
}

class ActionRequest(BaseModel):
    action: str  # "approve", "retry"
    modified_json: str = None # El JSON reconstruido para crear archivos
    markdown_content: str = None # El texto del editor para guardar el .md
    new_api_key: str = None

# --- FUNCIONES ---

def load_agents():
    files = glob.glob(os.path.join(AGENTS_DIR, "*.md"))
    def get_file_number(filepath):
        match = re.search(r'(\d+)', os.path.basename(filepath))
        return int(match.group(1)) if match else 9999
    files.sort(key=get_file_number)

    loaded = []
    for idx, fpath in enumerate(files):
        with open(fpath, "r", encoding="utf-8") as f:
            clean_name = os.path.basename(fpath).replace(".md", "").replace("_", " ").title()
            loaded.append({"id": idx, "name": clean_name, "content": f.read()})
    return loaded

def save_generated_files(json_data, md_content, agent_index, agent_name):
    """
    Guarda 3 cosas:
    1. Los archivos reales del proyecto (src/index.js...)
    2. El log .JSON del agente
    3. El log .MD del agente
    """
    logs_msgs = []
    
    # 1. GUARDAR ARCHIVOS DEL PROYECTO
    files_list = json_data if isinstance(json_data, list) else [json_data]
    for item in files_list:
        filename = item.get("filename")
        content = item.get("content")
        
        if filename and content:
            full_path = os.path.join(OUTPUT_DIR, filename)
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            with open(full_path, "w", encoding="utf-8") as f:
                f.write(content)
            logs_msgs.append(f"✅ Proyecto: {filename}")

    # 2. GUARDAR EVIDENCIA (.JSON y .MD)
    safe_name = f"{agent_index + 1:02d}_{agent_name.replace(' ', '_')}"
    
    # Guardar JSON
    json_path = os.path.join(LOGS_DIR, f"{safe_name}.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(json_data, f, indent=2)
    logs_msgs.append(f"📋 Log JSON: _logs/{safe_name}.json")

    # Guardar MD (Exactamente lo que viste en el editor)
    md_path = os.path.join(LOGS_DIR, f"{safe_name}.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content if md_content else "No content")
    logs_msgs.append(f"📝 Log MD: _logs/{safe_name}.md")
            
    return logs_msgs

# --- ENDPOINTS ---

@app.get("/")
async def index():
    return HTMLResponse(content=open("static/index.html", "r", encoding="utf-8").read())

@app.post("/start")
async def start_pipeline(request: Request):
    body = await request.json()
    
    # Limpiar logs anteriores si se reinicia
    if os.path.exists(LOGS_DIR):
        shutil.rmtree(LOGS_DIR)
    os.makedirs(LOGS_DIR, exist_ok=True)

    pipeline_state["agents"] = load_agents()
    pipeline_state["current_agent_index"] = 0
    pipeline_state["context"] = body.get("briefing", "")
    return {"msg": "Iniciado", "total_agents": len(pipeline_state["agents"])}

@app.post("/process_step")
async def process_step():
    idx = pipeline_state["current_agent_index"]
    agents = pipeline_state["agents"]
    
    if idx >= len(agents): return {"status": "finished"}

    agent = agents[idx]
    
    system_prompt = f"""
    {agent['content']}
    
    INSTRUCCIONES TÉCNICAS (STRICT JSON):
    1. Genera UNICAMENTE un objeto JSON o una lista de objetos.
    2. Formato: {{ "filename": "ruta/archivo.ext", "content": "..." }}
    3. NO incluyas markdown, ni saludos. SOLO JSON PURO.
    """
    
    try:
        client = OpenAI(api_key=pipeline_state["api_key"], base_url="https://api.deepseek.com")
        response = client.chat.completions.create(
            model="deepseek-coder",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"CONTEXTO PROYECTO:\n{pipeline_state['context']}"}
            ],
            temperature=0.1, stream=False
        )
        raw = response.choices[0].message.content
        pipeline_state["current_output"] = raw
        
        return {"status": "waiting_approval", "agent": agent["name"], "output": raw}
    except Exception as e:
        return {"status": "error", "msg": str(e)}

@app.post("/action")
async def human_action(req: ActionRequest):
    idx = pipeline_state["current_agent_index"]
    agent_name = pipeline_state["agents"][idx]["name"]

    if req.action == "approve":
        # Usamos el JSON modificado que viene del frontend
        try:
            parsed_data = json.loads(req.modified_json)
        except:
            return {"success": False, "msg": "JSON inválido en el servidor."}
            
        # Guardamos TODO (Archivos, JSON log, MD log)
        logs = save_generated_files(parsed_data, req.markdown_content, idx, agent_name)
        
        # Añadir al contexto para el siguiente agente
        pipeline_state["context"] += f"\n\n--- RESULTADO AGENTE {idx+1} ({agent_name}) ---\n{req.modified_json}"
        pipeline_state["current_agent_index"] += 1
        
        return {"success": True, "logs": logs, "next_step": True}

    elif req.action == "retry":
        if req.new_api_key: pipeline_state["api_key"] = req.new_api_key
        # No avanzamos índice, el frontend volverá a llamar process_step
        return {"success": True, "next_step": False}

if __name__ == "__main__":
    import uvicorn
    print("🚀 Scriptflow Pro v3.0 - Logs habilitados")
    uvicorn.run(app, host="0.0.0.0", port=8000)