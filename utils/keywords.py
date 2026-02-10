MAP = {
    "light": ["paneer wrap", "egg sandwich", "veg omelette"],
    "heavy": ["chicken biryani", "rajma chawal", "pizza"],
    "snack": ["sandwich", "fruit bowl", "corn chaat"]
}

LABELS = {
    "light": "Light protein meal",
    "heavy": "Heavy energy meal",
    "snack": "Quick snack"
}

def get_keywords(cat):
    return MAP[cat]

def get_label(cat):
    return LABELS[cat]

