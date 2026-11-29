def clean_id(raw: str) -> str:
    return raw.strip().upper()

def clean_ids(ids: list[str])->list[str]:
    result = []
    for raw in ids:
        cleaned = raw.strip().upper()
        if cleaned != "":
            result.append(cleaned)
    return result

def clean_sex(raw: str) -> str:
    if not isinstance(raw , str) :
            raise TypeError ("need a string")
    sex_map = {
        "f": "F",
        "female": "F",
        "m": "M",
        "male": "M"
    }
    
    
    return sex_map.get(raw.strip().lower(), "unknown")