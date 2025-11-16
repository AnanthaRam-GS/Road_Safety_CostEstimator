import math
import pandas as pd
import re

irc_df = pd.read_csv("data/irc_standards.csv")
fallback_df = pd.read_csv("data/intervention_master.csv")

def num(x, default=None):
    """Safe float converter."""
    try:
        if x is None:
            return default
        if str(x).lower() == "nan":
            return default
        return float(x)
    except:
        return default


def get_irc(intervention, key):
    row = irc_df[irc_df["intervention"] == intervention]
    if len(row) == 0:
        return None
    val = row.iloc[0].get(key)
    return None if pd.isna(val) else val


def get_fallback(intervention, key):
    row = fallback_df[fallback_df["intervention"] == intervention]
    if len(row) == 0:
        return None
    val = row.iloc[0].get(key)
    return None if pd.isna(val) else val


def use_irc_first(intervention, key):
    val = get_irc(intervention, key)
    if val not in [None, "", "nan"]:
        return val
    return get_fallback(intervention, key)

def compute_sign_quantities(intervention):
    shape = get_fallback(intervention, "shape") or "rectangle"
    raw_size = str(get_fallback(intervention, "default_size_mm") or "600x900")

    if "x" in raw_size.lower():
        try:
            w, h = raw_size.lower().split("x")
            w, h = int(w), int(h)
        except:
            w, h = 600, 900
    else:
        w = h = int(raw_size)

    if shape == "rectangle":
        area = (w / 1000) * (h / 1000)
    else:
        r = (w / 1000) / 2
        area = math.pi * r * r

    wastage = num(use_irc_first(intervention, "wastage"), 0.10)
    retro_area = area * (1 + wastage)

    pole_height = num(use_irc_first(intervention, "pole_height_m"), 3)
    foundation = num(use_irc_first(intervention, "foundation_m3"), 0.05)

    return {
        "sign_area_m2": round(area, 3),
        "retro_area_m2": round(retro_area, 3),
        "pole_length_m": round(pole_height, 2),
        "foundation_m3": round(foundation, 3),
        "bolt_sets": 4
    }

def compute_longitudinal_marking(intervention, length_m):
    stripe = num(use_irc_first(intervention, "stripe_width_mm"), 150)
    gap = num(use_irc_first(intervention, "gap_width_mm"), 100)
    thickness = num(use_irc_first(intervention, "thickness_mm"), 2.5)
    beads_rate = num(use_irc_first(intervention, "beads_rate"), 0.35)

    area = num(length_m, 200) * (stripe / 1000)
    paint = area * (thickness / 2.5) * 5.5
    beads = area * beads_rate

    return {
        "stripe_width_mm": stripe,
        "length_m": length_m,
        "area_m2": round(area, 2),
        "thermoplastic_kg": round(paint, 2),
        "beads_kg": round(beads, 2)
    }

def compute_zebra_crossing(intervention):
    stripe = num(use_irc_first(intervention, "stripe_width_mm"), 500)
    gap = num(use_irc_first(intervention, "gap_width_mm"), 500)
    thickness = num(use_irc_first(intervention, "thickness_mm"), 2.5)
    beads_rate = num(use_irc_first(intervention, "beads_rate"), 0.35)

    total_width = 7.0     
    cycle = stripe + gap
    cycles = int((total_width * 1000) / cycle)

    stripe_area = (stripe / 1000) * total_width
    total_area = stripe_area * cycles

    paint = total_area * (thickness / 2.5) * 5.5
    beads = total_area * beads_rate

    return {
        "stripe_count": cycles,
        "total_area_m2": round(total_area, 2),
        "thermoplastic_kg": round(paint, 2),
        "beads_kg": round(beads, 2)
    }

def compute_road_studs(intervention, length_m, spacing_m=None):
    spacing = num(spacing_m, num(use_irc_first(intervention, "spacing_m"), 10))
    count = int(num(length_m, 200) / spacing)
    return {"stud_count": count, "spacing_m": spacing}

def compute_pothole_from_text(issue_text):
    text = issue_text.lower()

    m_area = re.search(r'(\d+(\.\d+)?)\s*sqm', text)
    m_count = re.search(r'(\d+)\s*pothole', text)

    area_sqm = float(m_area.group(1)) if m_area else 1.0
    count = int(m_count.group(1)) if m_count else 1

    depth_mm = 20
    volume = area_sqm * (depth_mm / 1000)
    mix_kg = volume * 2300

    binder = mix_kg * 0.055
    aggregate = mix_kg - binder
    tack = area_sqm * 0.30

    return {
        "area_sqm": area_sqm,
        "pothole_count": count,
        "volume_m3": round(volume, 4),
        "mix_weight_kg": round(mix_kg, 2),
        "binder_kg": round(binder, 2),
        "aggregate_kg": round(aggregate, 2),
        "tack_coat_l": round(tack, 2)
    }

def compute_solar_blinker(intervention):
    return {"led_units": 1, "battery_units": 1, "controller_units": 1, "wiring_kits": 1}

def compute_street_lights(intervention, length_m):
    spacing = num(use_irc_first(intervention, "spacing_m"), 30)
    length_m = num(length_m, 400)
    lights = int(length_m / spacing) + 1

    return {
        "lights": lights,
        "concrete_m3": round(lights * 0.54, 2),
        "cable_m": lights * 10
    }

def compute_repetitive_marker(intervention, length_m):
    spacing = num(use_irc_first(intervention, "spacing_m"), 10)
    count = int(num(length_m, 200) / spacing)

    return {
        "unit_count": count,
        "spacing_m": spacing,
        "concrete_m3": round(count * 0.0405, 3)
    }

def compute_longitudinal_quantities(length_m=200, intervention="Longitudinal Marking Repainting", **_):
    return compute_longitudinal_marking(intervention, length_m)

def compute_ped_crossing_repaint_quantities(intervention="Pedestrian Crossing Repainting"):
    return compute_zebra_crossing(intervention)

def compute_ped_crossing_install_quantities(intervention="Pedestrian Crossing Installation"):
    return compute_zebra_crossing(intervention)

def compute_road_stud_quantities(length_m=200, spacing_m=None, intervention="Road Stud Installation"):
    return compute_road_studs(intervention, length_m, spacing_m)

def compute_fmm_quantities(length_m=200, intervention="FMM Installation"):
    return compute_repetitive_marker(intervention, length_m)

def compute_delineator_quantities(length_m=200, intervention="Delineator Installation"):
    return compute_repetitive_marker(intervention, length_m)

def compute_solar_blinker_quantities(intervention="Solar Blinker Repair"):
    return compute_solar_blinker(intervention)

def compute_street_light_quantities(length_m=400, intervention="Street Lighting Installation"):
    return compute_street_lights(intervention, length_m)

# NEW → pothole wrapper
def compute_pothole_quantities(issue_text, intervention="Pothole Repair"):
    return compute_pothole_from_text(issue_text)
