def load_contacts_page():
    """Возвращает странику с контактами"""
    with open("src/contacts.html", "r", encoding="utf-8") as f:
        return f.read()