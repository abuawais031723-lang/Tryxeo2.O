import os
from fastapi import FastAPI
from pydantic import BaseModel
import httpx

app = FastAPI()

class ScanRequest(BaseModel):
    niche: str

@app.post("/api/scan")
async def execute_global_live_internet_scan(request: ScanRequest):
    try:
        # Retrieve billing active key safely via secure environment vars
        GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
        if not GEMINI_API_KEY:
            return {"success": False, "error": "GEMINI_API_KEY identifier mismatch or missing on hosting cluster configuration."}
        
        gemini_endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
        
        system_instruction = (
            "You are the structural brain of the TryXeo Asymmetric Market Intelligence System, executing live operations.\n"
            "Your target is to completely isolate surface-level marketing data and locate 5 hidden, highly-profitable, long-tail keywords "
            "and transactional micro-niches that drive immediate buyer actions, viral velocity, and instant revenue.\n\n"
            "CRITICAL PROTOCOLS:\n"
            "1. LINGUISTIC ALIGNMENT: Read the operator input. If the input market is provided in Urdu, Roman Urdu, Arabic, German, "
            "or any regional script, structure the complete data extraction findings in that specific language context seamlessly.\n"
            "2. LIVE DATA grounding: Activate the core googleSearch tool injection to crawl active discussion forums, e-commerce transaction logs, "
            "and target behaviors relevant explicitly for the current real-time calendar year 2026.\n"
            "3. ZERO FILLER: No introductions, greetings, metadata statements, or formatting notes. Provide straight data array output instantly.\n\n"
            "STRICT DISCOVERY STRUCTURE:\n"
            "* **[Keyword/Niche Node]** | Traffic Intensity: [Estimated Volume] | Intent Class: [Buyer/Viral] | **Operational Capture Strategy:** [1-Sentence aggressive execution plan to dominate this search trend]."
        )

        json_payload = {
            "contents": [{
                "parts": [{"text": f"Locate ultra-targeted keywords and commercial intents for this specific industry market: {request.niche}"}]
            }],
            "systemInstruction": {"parts": [{"text": system_instruction}]},
            "tools": [{"googleSearch": {}}],
            "generationConfig": {"temperature": 0.15, "topP": 0.95}
        }

        headers = {"Content-Type": "application/json"}

        async with httpx.AsyncClient(timeout=45.0) as client:
            response = await client.post(gemini_endpoint, headers=headers, json=json_payload)
            response_data = response.json()

        if "candidates" in response_data:
            ai_data_output = response_data["candidates"][0]["content"]["parts"][0]["text"]
            return {"success": True, "payload": ai_data_output}
        else:
            error_msg = response_data.get("error", {}).get("message", "Internal processing exception.")
            return {"success": False, "error": f"Cloud Engine Error: {error_msg}"}

    except httpx.TimeoutException:
        return {"success": False, "error": "Upstream network response timeout from global search index layers."}
    except Exception as e:
        return {"success": False, "error": f"Critical server runtime break: {str(e)}"}