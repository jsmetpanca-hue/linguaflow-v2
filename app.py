"""LinguaFlow - AI Translation & Localization Platform"""
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# ── Demo Data ──────────────────────────────────────────────────────────────────

PROJECTS = [
    {
        "id": "proj-001",
        "name": "EcoSmart Mobile App",
        "client": "GreenTech Solutions",
        "status": "active",
        "progress": 72,
        "words_total": 48500,
        "words_translated": 34920,
        "languages": ["en", "es", "fr", "de", "ja"],
        "deadline": "2026-06-15",
        "created": "2026-03-01",
    },
    {
        "id": "proj-002",
        "name": "FinDash Documentation",
        "client": "PayFlow Inc.",
        "status": "active",
        "progress": 45,
        "words_total": 120000,
        "words_translated": 54000,
        "languages": ["en", "zh", "ko", "pt"],
        "deadline": "2026-07-30",
        "created": "2026-04-10",
    },
    {
        "id": "proj-003",
        "name": "MedConnect UI Strings",
        "client": "HealthBridge Corp",
        "status": "review",
        "progress": 91,
        "words_total": 18200,
        "words_translated": 16562,
        "languages": ["en", "ar", "hi", "pt"],
        "deadline": "2026-05-28",
        "created": "2026-02-15",
    },
]

LANGUAGE_PAIRS = [
    {"source": "en", "target": "es", "source_name": "English", "target_name": "Spanish", "segments": 8420, "quality": 96.2},
    {"source": "en", "target": "fr", "source_name": "English", "target_name": "French", "segments": 6315, "quality": 94.8},
    {"source": "en", "target": "de", "source_name": "English", "target_name": "German", "segments": 5190, "quality": 93.5},
    {"source": "en", "target": "ja", "source_name": "English", "target_name": "Japanese", "segments": 4780, "quality": 91.7},
    {"source": "en", "target": "zh", "source_name": "English", "target_name": "Chinese", "segments": 7200, "quality": 95.1},
]

AI_AGENTS = [
    {"name": "Translator MiMo V2.5 Pro", "role": "Primary Translator", "tokens": "6.8M", "status": "active", "accuracy": 96.4, "tasks_completed": 12840, "icon": "🌐"},
    {"name": "Context Analyzer", "role": "Contextual Understanding", "tokens": "4.2M", "status": "active", "accuracy": 94.8, "tasks_completed": 8920, "icon": "🔍"},
    {"name": "Quality Checker", "role": "QA & Proofreading", "tokens": "3.1M", "status": "active", "accuracy": 97.2, "tasks_completed": 6310, "icon": "✅"},
    {"name": "Glossary Manager", "role": "Terminology Consistency", "tokens": "2.4M", "status": "idle", "accuracy": 98.1, "tasks_completed": 4150, "icon": "📖"},
]

TM_ENTRIES = [
    {"source": "Welcome to our application", "target": "Bienvenido a nuestra aplicación", "lang": "en→es", "score": 99, "usage": 142},
    {"source": "Please enter your credentials", "target": "Veuillez saisir vos identifiants", "lang": "en→fr", "score": 97, "usage": 89},
    {"source": "Settings saved successfully", "target": "Einstellungen erfolgreich gespeichert", "lang": "en→de", "score": 98, "usage": 76},
    {"source": "An error occurred. Please try again.", "target": "エラーが発生しました。もう一度お試しください。", "lang": "en→ja", "score": 96, "usage": 64},
    {"source": "Your session has expired", "target": "Sesión caducada", "lang": "en→es", "score": 95, "usage": 53},
    {"source": "Click here to reset your password", "target": "Cliquez ici pour réinitialiser votre mot de passe", "lang": "en→fr", "score": 94, "usage": 47},
]

QUALITY_METRICS = [
    {"label": "Overall Quality Score", "value": 95.4, "trend": "up"},
    {"label": "Terminology Consistency", "value": 97.8, "trend": "up"},
    {"label": "Fluency Rating", "value": 93.6, "trend": "stable"},
    {"label": "Accuracy Rating", "value": 96.1, "trend": "up"},
]

# Translation editor demo segments
EDITOR_SEGMENTS = [
    {"id": 1, "source": "Welcome to LinguaFlow, the AI-powered translation platform.", "target": "Bienvenido a LinguaFlow, la plataforma de traducción impulsada por IA.", "status": "approved"},
    {"id": 2, "source": "Our intelligent agents work together to deliver accurate translations.", "target": "Nuestros agentes inteligentes trabajan juntos para entregar traducciones precisas.", "status": "approved"},
    {"id": 3, "source": "The translation memory stores previously translated segments for reuse.", "target": "La memoria de traducción almacena segmentos traducidos anteriormente para su reutilización.", "status": "translated"},
    {"id": 4, "source": "Quality scores are calculated using multiple AI evaluation criteria.", "target": "", "status": "pending"},
    {"id": 5, "source": "Glossary terms are automatically detected and highlighted.", "target": "", "status": "pending"},
    {"id": 6, "source": "Context analysis ensures translations maintain the original meaning.", "target": "", "status": "pending"},
]


# ── Routes ─────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html", projects=PROJECTS, language_pairs=LANGUAGE_PAIRS, agents=AI_AGENTS, tm_entries=TM_ENTRIES, quality_metrics=QUALITY_METRICS, editor_segments=EDITOR_SEGMENTS)

@app.route("/api/projects")
def api_projects():
    return jsonify(PROJECTS)

@app.route("/api/agents")
def api_agents():
    return jsonify(AI_AGENTS)

@app.route("/api/translate", methods=["POST"])
def api_translate():
    data = request.get_json(force=True)
    source = data.get("source", "")
    # Simulated translation
    translations = {
        "en": {"es": "Traducción generada por IA", "fr": "Traduction générée par IA", "de": "KI-generierte Übersetzung", "ja": "AI生成翻訳", "zh": "AI生成翻译"},
    }
    target_lang = data.get("target", "es")
    result = translations.get("en", {}).get(target_lang, f"[Translated to {target_lang}]")
    return jsonify({"translation": result, "confidence": 94.7, "agent": "Translator MiMo V2.5 Pro"})

@app.route("/api/tm-search", methods=["POST"])
def api_tm_search():
    data = request.get_json(force=True)
    query = data.get("query", "").lower()
    matches = [e for e in TM_ENTRIES if query in e["source"].lower()] if query else TM_ENTRIES[:3]
    return jsonify(matches)


# ── Main ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5800, debug=True)
