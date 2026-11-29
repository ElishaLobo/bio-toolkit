def clean_ids(ids):
    result = []
    for raw in ids:
        cleaned = raw.strip().upper()
        if cleaned != "":
            result.append(cleaned)
    return result

def clean_sex(raw):
    sex_map = {
        "f": "F",
        "female": "F",
        "m": "M",
        "male": "M"
    }
    return sex_map.get(raw.strip().lower(), "unknown")