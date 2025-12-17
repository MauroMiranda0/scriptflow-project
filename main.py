import os
import json
import glob
import re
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
os.makedirs(OUTPUT_DIR, exist_ok=True)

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
    action: str
    modified_output: str = None
    new_api_key: str = None

# --- FUNCIONES DE INGENIERÍA ---

def load_agents():
    # Carga numérica robusta (1.md antes que 10.md)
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

def clean_and_parse_json(raw_text):
    """
    LIMPIEZA AUTOMÁTICA: Extrae JSON ignorando saludos o bloques markdown.
    """
    try:
        # 1. Intento directo
        return json.loads(raw_text)
    except json.JSONDecodeError:
        # 2. Buscar bloque de código ```json ... ```
        match = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", raw_text, re.MULTILINE)
        if match:
            try: return json.loads(match.group(1))
            except: pass
        
        # 3. Buscar estructura JSON cruda ({...} o [...])
        try:
            raw_text = raw_text.strip()
            if "{" in raw_text:
                start = raw_text.find('{')
                end = raw_text.rfind('}') + 1
                return json.loads(raw_text[start:end])
            elif "[" in raw_text:
                start = raw_text.find('[')
                end = raw_text.rfind(']') + 1
                return json.loads(raw_text[start:end])
        except:
            pass
    return None

def save_generated_files(json_data):
    """
    CREACIÓN REAL: Crea carpetas recursivas y escribe archivos.
    """
    logs = []
    files_list = json_data if isinstance(json_data, list) else [json_data]
    
    for item in files_list:
        filename = item.get("filename")
        content = item.get("content")
        
        if filename and content:
            full_path = os.path.join(OUTPUT_DIR, filename)
            # Crea carpetas automáticamente (frontend/assets/css/...)
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            
            with open(full_path, "w", encoding="utf-8") as f:
                f.write(content)
            
            logs.append(f"✅ Archivo creado: {filename}")
        else:
            logs.append(f"⚠️ Error: JSON incompleto para un archivo.")
            
    return logs

# --- ENDPOINTS ---

@app.get("/")
async def index():
    return HTMLResponse(content=open("static/index.html", "r", encoding="utf-8").read())

@app.post("/start")
async def start_pipeline(request: Request):
    body = await request.json()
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
    INSTRUCCIÓN DE SALIDA: Devuelve SOLO un objeto JSON (o lista de objetos) con:
    {{ "filename": "ruta/archivo.ext", "content": "CODIGO..." }}
    """
    
    try:
        client = OpenAI(api_key=pipeline_state["api_key"], base_url="https://api.deepseek.com")
        response = client.chat.completions.create(
            model="deepseek-coder",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"CONTEXTO:\n{pipeline_state['context']}"}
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
    if req.action == "approve":
        content = req.modified_output if req.modified_output else pipeline_state["current_output"]
        parsed = clean_and_parse_json(content)
        
        if not parsed:
            return {"success": False, "msg": "❌ El código no es un JSON válido."}
            
        logs = save_generated_files(parsed)
        pipeline_state["context"] += f"\n\n--- OUTPUT {pipeline_state['current_agent_index']} ---\n{content}"
        pipeline_state["current_agent_index"] += 1
        
        return {"success": True, "logs": logs, "next_step": True}

    elif req.action == "retry":
        if req.new_api_key: pipeline_state["api_key"] = req.new_api_key
        return {"success": True, "next_step": False}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)