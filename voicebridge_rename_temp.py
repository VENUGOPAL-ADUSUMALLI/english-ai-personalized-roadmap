from pathlib import Path
import sys
replacements = {
    'speakify_frontend/package.json': {'"speakify_frontend"': '"voicebridge_frontend"'},
    'speakify_frontend/package-lock.json': {'"speakify_frontend"': '"voicebridge_frontend"'},
    'speakify_frontend/src/services/api.js': {
        "localStorage.getItem('speakify_tokens')": "localStorage.getItem('voicebridge_tokens')",
        "localStorage.removeItem('speakify_tokens')": "localStorage.removeItem('voicebridge_tokens')",
    },
    'speakify_frontend/src/services/authService.js': {
        "const TOKEN_STORAGE_KEY = 'speakify_tokens'": "const TOKEN_STORAGE_KEY = 'voicebridge_tokens'",
        "const USER_STORAGE_KEY = 'speakify_user'": "const USER_STORAGE_KEY = 'voicebridge_user'",
    },
}
for file_name, reps in replacements.items():
    path = Path(file_name)
    text = path.read_text(encoding='utf-8')
    for old, new in reps.items():
        if old not in text:
            sys.exit(f'Missing pattern in {file_name}: {old}')
        text = text.replace(old, new)
    path.write_text(text, encoding='utf-8')
print('patched files successfully')
