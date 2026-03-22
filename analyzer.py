import cv2
import numpy as np
from PIL import Image
import io

# Color ranges (HSV) mapped to soil values
# These are approximate — tune them with real strip photos later
COLOR_MAP = {
    "pH": [
        {"range": ([0, 50, 50], [10, 255, 255]),   "value": 4.5, "label": "Very Acidic"},
        {"range": ([11, 50, 50], [25, 255, 255]),  "value": 5.5, "label": "Acidic"},
        {"range": ([26, 50, 50], [35, 255, 255]),  "value": 6.5, "label": "Neutral"},
        {"range": ([36, 50, 50], [85, 255, 255]),  "value": 7.5, "label": "Alkaline"},
        {"range": ([86, 50, 50], [130, 255, 255]), "value": 8.5, "label": "Very Alkaline"},
    ],
    "nitrogen": [
        {"range": ([0, 0, 180], [180, 30, 255]),   "value": "Low",    "label": "Low N"},
        {"range": ([0, 30, 100], [180, 100, 200]), "value": "Medium", "label": "Medium N"},
        {"range": ([0, 100, 50], [180, 255, 150]), "value": "High",   "label": "High N"},
    ],
}

def extract_strip_region(image_bytes):
    """Crop the central strip region from the photo"""
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    h, w = img.shape[:2]
    # Take center 60% of image — where the strip likely is
    top    = int(h * 0.2)
    bottom = int(h * 0.8)
    left   = int(w * 0.2)
    right  = int(w * 0.8)
    
    return img[top:bottom, left:right]

def dominant_hsv(region):
    """Get the dominant HSV color in a region"""
    hsv = cv2.cvtColor(region, cv2.COLOR_BGR2HSV)
    # Average HSV across all pixels
    avg = np.mean(hsv.reshape(-1, 3), axis=0)
    return avg  # [H, S, V]

def match_color(hsv_value, color_entries):
    """Find which color range the HSV value falls into"""
    h, s, v = hsv_value
    for entry in color_entries:
        lo, hi = entry["range"]
        if lo[0] <= h <= hi[0] and lo[1] <= s <= hi[1] and lo[2] <= v <= hi[2]:
            return entry
    # Fallback to middle entry
    return color_entries[len(color_entries) // 2]

def analyze_strip(image_bytes: bytes) -> dict:
    """Main function — takes image bytes, returns soil readings"""
    strip = extract_strip_region(image_bytes)
    h, w = strip.shape[:2]

    # Divide strip into zones (top = pH, middle = N, bottom = P/K)
    zones = {
        "pH":       strip[0         : h//4,     :],
        "nitrogen": strip[h//4      : h//2,      :],
        "phosphorus": strip[h//2    : 3*h//4,    :],
        "potassium":  strip[3*h//4  : h,         :],
    }

    ph_hsv  = dominant_hsv(zones["pH"])
    n_hsv   = dominant_hsv(zones["nitrogen"])

    ph_result = match_color(ph_hsv,  COLOR_MAP["pH"])
    n_result  = match_color(n_hsv,   COLOR_MAP["nitrogen"])

    return {
        "pH":         ph_result["value"],
        "pH_label":   ph_result["label"],
        "nitrogen":   n_result["value"],
        "phosphorus": "Medium",   # placeholder for now
        "potassium":  "Low",      # placeholder for now
    }