# advisory.py

ADVICE_PLANS = {
    "acidic_low_n": {
        "summary": "Soil is acidic and nitrogen-deficient",
        "plan": [
            "Season 1: Add one handful of lime per square metre before sowing. Do not add urea.",
            "Season 2: Plant cowpea or groundnut to naturally fix nitrogen in soil.",
            "Season 3: Soil is ready — sow ragi or jowar normally."
        ],
        "audio_file": "acidic_low_n.mp3"
    },
    "acidic_medium_n": {
        "summary": "Soil is acidic but nitrogen is okay",
        "plan": [
            "Season 1: Add lime before sowing. Reduce urea by half.",
            "Season 2: Add compost or farmyard manure instead of chemical fertiliser.",
            "Season 3: Sow ragi normally. Monitor pH again after harvest."
        ],
        "audio_file": "acidic_medium_n.mp3"
    },
    "neutral_low_n": {
        "summary": "Soil pH is good but nitrogen is low",
        "plan": [
            "Season 1: Plant cowpea as intercrop alongside main crop.",
            "Season 2: Add farmyard manure or vermicompost before sowing.",
            "Season 3: Sow ragi or jowar — soil should be recovered."
        ],
        "audio_file": "neutral_low_n.mp3"
    },
    "neutral_medium_n": {
        "summary": "Soil is healthy",
        "plan": [
            "Season 1: Sow ragi as normal. Maintain current practices.",
            "Season 2: Add light compost after harvest.",
            "Season 3: Rotate with cowpea to maintain nitrogen levels."
        ],
        "audio_file": "neutral_medium_n.mp3"
    },
    "alkaline_low_n": {
        "summary": "Soil is alkaline and nitrogen-deficient",
        "plan": [
            "Season 1: Add sulfur or gypsum to reduce alkalinity. Avoid lime.",
            "Season 2: Plant green manure crop like dhaincha before monsoon.",
            "Season 3: Sow jowar — it tolerates alkaline soil better than ragi."
        ],
        "audio_file": "alkaline_low_n.mp3"
    },
    "default": {
        "summary": "Soil needs attention",
        "plan": [
            "Season 1: Avoid chemical fertilisers this season.",
            "Season 2: Add compost and let soil recover.",
            "Season 3: Test soil again before sowing."
        ],
        "audio_file": "default.mp3"
    }
}

def get_advice(pH: float, nitrogen: str) -> dict:
    """Match soil readings to an advice plan"""

    # Determine pH category
    if pH <= 6.0:
        ph_category = "acidic"
    elif pH <= 7.5:
        ph_category = "neutral"
    else:
        ph_category = "alkaline"

    # Determine nitrogen category
    n_category = nitrogen.lower()  # "low", "medium", "high"
    if n_category == "high":
        n_category = "medium"  # treat high same as medium for advice

    # Build key and look up plan
    key = f"{ph_category}_{n_category}_n"
    advice = ADVICE_PLANS.get(key, ADVICE_PLANS["default"])

    return {
        "summary": advice["summary"],
        "plan": advice["plan"],
        "audio_file": advice["audio_file"]
    }