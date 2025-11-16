import re

def normalize(text):
    return re.sub(r'\s+', ' ', text.lower()).strip()

def classify_intervention(issue_text):

    text = normalize(issue_text)

    if any(p in text for p in [
        "pedestrian crossing sign",
        "missing pedestrian sign",
        "pedestrian sign shall be provided",
        "pedestrian sign missing"
    ]):
        return "Pedestrian Crossing Sign"

    if any(p in text for p in [
        "pedestrian crossing marking",
        "zebra crossing",
        "crossing markings",
        "faded pedestrian crossing",
        "marking across the road"
    ]):
        return "Pedestrian Crossing Repainting"

    if "pedestrian crossing shall be provided" in text:
        return "Pedestrian Crossing Installation"

    if any(p in text for p in [
        "longitudinal marking",
        "edge lines",
        "center line",
        "lane marking",
        "line markings faded"
    ]):
        return "Longitudinal Marking Repainting"

    if any(p in text for p in ["road stud", "retroreflective"]):
        return "Road Stud Installation"

    if "speed limit" in text:
        return "Speed Limit Sign"

    if "school ahead" in text:
        return "School Ahead Sign"

    if "side road ahead" in text:
        return "Side Road Ahead Sign"

    if "fuel station" in text or "fuel pump" in text:
        return "Fuel Station Ahead Sign"

    if "pothole" in text:
        return "Pothole Repair"

    if "solar blinker" in text:
        return "Solar Blinker Repair"

    if "fmm" in text:
        return "FMM Installation"

    if "delineator" in text:
        return "Delineator Installation"

    if "no parking" in text:
        return "No Parking Sign"
    
    if any(p in text for p in [
    "entire stretch",
    "stretch lacks",
    "entire corridor",
    "full stretch"
    ]):
        return "Longitudinal Marking Repainting"

    return "Unknown Intervention"
