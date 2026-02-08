import os
import base64

# Nom du dossier de l'extension
folder = "gemini_to_notion_extension"

# Contenu des fichiers
manifest = """{
  "manifest_version": 3,
  "name": "Gemini to Notion Fixer",
  "version": "1.0",
  "description": "Corrige le formatage Markdown de Gemini pour Notion.",
  "permissions": ["clipboardRead", "clipboardWrite"],
  "action": {
    "default_popup": "popup.html",
    "default_icon": "icon.png"
  }
}"""

html = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="header">
        <h1>🚀 Gemini → Notion</h1>
        <button id="btnAuto" class="btn-auto">⚡ Mode AUTO</button>
    </div>
    <div class="container">
        <textarea id="input" placeholder="Colle ton Markdown ici..."></textarea>
        <div class="actions">
            <button id="btnConvert" class="action-btn btn-blue">✨ Réparer</button>
            <button id="btnCopy" class="action-btn btn-green">📋 Copier</button>
        </div>
        <div id="status" class="status"></div>
    </div>
    <script src="popup.js"></script>
</body>
</html>"""

css = """body { width: 350px; padding: 15px; font-family: -apple-system, sans-serif; background: #f4f4f9; margin: 0; }
.header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px; }
h1 { font-size: 14px; margin: 0; color: #2c3e50; }
.btn-auto { background: #6f42c1; color: white; border: none; padding: 5px 10px; border-radius: 4px; cursor: pointer; font-weight: bold; font-size: 10px; transition: 0.2s; }
.btn-auto:hover { background: #59359a; }
textarea { width: 100%; height: 180px; border: 1px solid #ddd; border-radius: 6px; padding: 8px; box-sizing: border-box; font-family: 'Courier New', monospace; font-size: 12px; background: #fff; }
.actions { display: flex; gap: 8px; margin-top: 10px; }
.action-btn { flex: 1; border: none; padding: 10px; border-radius: 4px; color: white; font-weight: bold; cursor: pointer; font-size: 12px; }
.btn-blue { background: #007bff; }
.btn-green { background: #28a745; }
.status { text-align: center; margin-top: 10px; font-size: 11px; color: #6f42c1; height: 14px; font-weight: bold; }"""

js = """const languages = ["JavaScript", "JS", "TypeScript", "TS", "Bash", "Shell", "Python", "Yaml", "Yml", "Sql", "Html", "Css", "Json", "Docker", "Php", "C#", "C++", "C"];

function escapeRegExp(string) {
    return string.replace(/[.*+?^${}()|[\]\\\/]/g, '\\\\$&');
}

function cleanMarkdown(text) {
    let result = text;
    languages.forEach(lang => {
        const safeLang = escapeRegExp(lang);
        const regex = new RegExp("^" + safeLang + "\\\\s*\\\\n+([\\\\s\\\\S]+?)(?=\\\\n\\\\n|\\\\n[A-Z][a-z]|\\\\n#|$)", "gmi");
        let cleanLang = lang.toLowerCase();
        if (cleanLang === 'js') cleanLang = 'javascript';
        if (cleanLang === 'ts') cleanLang = 'typescript';
        result = result.replace(regex, "```" + cleanLang + "\\n$1\\n```");
    });
    result = result.replace(/\\\\[!(TIP|IMPORTANT|NOTE|WARNING)\\\\]/gi, "> **$1 :**");
    return result;
}

function showStatus(msg) {
    const status = document.getElementById('status');
    status.innerText = msg;
    setTimeout(() => status.innerText = "", 3000);
}

document.getElementById('btnAuto').addEventListener('click', async () => {
    try {
        const text = await navigator.clipboard.readText();
        if (!text) return showStatus("❌ Presse-papier vide");
        const fixed = cleanMarkdown(text);
        document.getElementById('input').value = fixed;
        await navigator.clipboard.writeText(fixed);
        showStatus("⚡ Lu, Corrigé, Copié !");
    } catch (e) { showStatus("Erreur : " + e.message); }
});

document.getElementById('btnConvert').addEventListener('click', () => {
    const area = document.getElementById('input');
    area.value = cleanMarkdown(area.value);
    showStatus("✨ Réparé !");
});

document.getElementById('btnCopy').addEventListener('click', async () => {
    await navigator.clipboard.writeText(document.getElementById('input').value);
    showStatus("📋 Copié !");
});"""

# Petite icône "Fusée" en base64 pour avoir un fichier image valide
icon_base64 = "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAAs0lEQVR42mNgGF7An4GBIRmI04E4A4p9gNgXiP0Z8AFfIPYFYn8g9mPAAr5A7AvE/vS3AGQA6H8Q+wCxHxD7AbEfUC8vEPsDMT8Of0H8YfI0SshYkAGghpA8jRAyFmTAZ0L6GCOEjAUZ8ImQvA8RQsYCHvAB0scYIWSsv0D8gZA+vI6hA0D9TID0YXsM6u8I6fP8GIQP08cA6WOP6GMQDvUfCInD6xjQ8f8fSByu58mNf7gBAKkYv6S07S9uAAAAAElFTkSuQmCC"

# Création du dossier et des fichiers
os.makedirs(folder, exist_ok=True)

files = {
    "manifest.json": manifest,
    "popup.html": html,
    "style.css": css,
    "popup.js": js
}

for filename, content in files.items():
    with open(os.path.join(folder, filename), "w", encoding="utf-8") as f:
        f.write(content)

# Création de l'icône
with open(os.path.join(folder, "icon.png"), "wb") as f:
    f.write(base64.b64decode(icon_base64))

print(f"✅ Extension générée avec succès dans le dossier : {folder}")