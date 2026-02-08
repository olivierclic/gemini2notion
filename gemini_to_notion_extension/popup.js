const languages = ["JavaScript", "JS", "TypeScript", "TS", "Bash", "Shell", "Python", "Yaml", "Yml", "Sql", "Html", "Css", "Json", "Docker", "Php", "C#", "C++", "C"];

function escapeRegExp(string) {
    return string.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&');
}

function cleanMarkdown(text) {
    let result = text;
    languages.forEach(lang => {
        const safeLang = escapeRegExp(lang);
        const regex = new RegExp("^" + safeLang + "\\s*\\n+([\\s\\S]+?)(?=\\n\\n|\\n[A-Z][a-z]|\\n#|$)", "gmi");
        let cleanLang = lang.toLowerCase();
        if (cleanLang === 'js') cleanLang = 'javascript';
        if (cleanLang === 'ts') cleanLang = 'typescript';
        result = result.replace(regex, "```" + cleanLang + "\n$1\n```");
    });
    result = result.replace(/\\[!(TIP|IMPORTANT|NOTE|WARNING)\\]/gi, "> **$1 :**");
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
});