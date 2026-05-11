import json, sys

ctx_file = r"C:\Users\admin\Desktop\test-case-writer-plus\.claude\session-context.txt"
with open(ctx_file, 'r', encoding='utf-8') as f:
    ctx = f.read()

data = {
    'hookSpecificOutput': {
        'hookEventName': 'SessionStart',
        'additionalContext': ctx
    }
}
json.dump(data, sys.stdout, ensure_ascii=False)
