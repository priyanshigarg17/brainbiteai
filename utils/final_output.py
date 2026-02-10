# from utils.productivity import compute_productivity
# from utils.energy import energy_impact
# from utils.keywords import get_keywords, get_label
# import urllib.parse


# def build_final_output(user, food_category):

#     keywords = get_keywords(food_category)
#     label = get_label(food_category)

#     zomato_links = [
#         f"https://www.zomato.com/search?q={urllib.parse.quote(k)}"
#         for k in keywords
#     ]

#     swiggy_links = [
#         f"https://www.swiggy.com/search?query={urllib.parse.quote(k)}"
#         for k in keywords
#     ]

#     search_more = {
#         "zomato": f"https://www.zomato.com/search?q={urllib.parse.quote(label)}",
#         "swiggy": f"https://www.swiggy.com/search?query={urllib.parse.quote(label)}"
#     }

#     return {
#         "suggested": label,
#         "keywords": keywords,
#         "zomato_links": zomato_links,
#         "swiggy_links": swiggy_links,
#         "search_more": search_more,
#         "energy_impact": energy_impact(user),
#         "productivity_score": compute_productivity(user)
#     }
from utils.keywords import get_keywords
from utils.energy import energy_impact
from utils.productivity import compute_productivity
print("FINAL OUTPUT MODULE LOADED")

CATEGORY_LABELS = {
    "snack": "Quick snack",
    "light": "Light protein meal",
    "heavy": "Heavy meal"
}

def build_final_output(user_data, category):

    keywords = get_keywords(category)

    return {
        "suggested": CATEGORY_LABELS[category],   # 🔥 category dependent
        "keywords": keywords,
        "zomato_links": [
            f"https://www.zomato.com/search?q={k.replace(' ', '%20')}"
            for k in keywords
        ],
        "swiggy_links": [
            f"https://www.swiggy.com/search?query={k.replace(' ', '%20')}"
            for k in keywords
        ],
        "search_more": {
            "zomato": f"https://www.zomato.com/search?q={CATEGORY_LABELS[category].replace(' ', '%20')}",
            "swiggy": f"https://www.swiggy.com/search?query={CATEGORY_LABELS[category].replace(' ', '%20')}"
        },
        "energy_impact": energy_impact(user_data),
        "productivity_score": compute_productivity(user_data)
    }
