notes = []

def add_note(note):
    notes.append(note)
    return f"📝 Note saved: {note}"

def get_notes():
    if not notes:
        return "No notes found."
    
    return "\n".join([f"{i+1}. {n}" for i, n in enumerate(notes)])