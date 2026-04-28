import re

def extract_action_items(text: str) -> list[str]:
    lines = [line.strip("- ") for line in text.splitlines() if line.strip()]
    results: list[str] = []
    
    # Regex patterns for sophisticated extraction
    patterns = [
        re.compile(r"^(todo|action|task):\s*(.*)", re.IGNORECASE),
        re.compile(r"\[\s*\]\s*(.*)"), # Checkbox style
        re.compile(r".*\b(must|need to|should)\b.*", re.IGNORECASE)
    ]
    
    for line in lines:
        normalized = line.lower()
        if normalized.startswith("todo:") or normalized.startswith("action:"):
            results.append(line)
        elif line.endswith("!"):
            results.append(line)
        else:
            for pattern in patterns:
                if pattern.match(line):
                    results.append(line)
                    break
    
    return [r.strip() for r in list(dict.fromkeys(results))] # Return unique items


