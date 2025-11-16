from modules.price_engine import get_price


def cost_sign(q):
    return {
        "aluminium_cost": q["sign_area_m2"] * get_price("Aluminium Sheet 2 mm"),
        "retro_cost":     q["retro_area_m2"] * get_price("Retro Sheet Type XI"),
        "pole_cost":      q["pole_length_m"] * get_price("GI Pipe 65 mm"),
        "foundation_cost": q["foundation_m3"] * get_price("M15 Concrete"),
        "bolt_cost":       q["bolt_sets"] * get_price("Bolt Set")
    }


def cost_longitudinal(q):
    return {
        "paint_cost": q["thermoplastic_kg"] * get_price("Thermoplastic Paint"),
        "beads_cost": q["beads_kg"] * get_price("Glass Beads")
    }


def cost_zebra(q):
    return {
        "paint_cost": q["thermoplastic_kg"] * get_price("Thermoplastic Paint"),
        "beads_cost": q["beads_kg"] * get_price("Glass Beads")
    }



def cost_studs(q):
    return {
        "stud_cost": q["stud_count"] * get_price("Road Stud Bidirectional")
    }


def cost_pothole(q):
    """
    q fields:
      area_sqm
      pothole_count
      volume_m3
      mix_weight_kg
      binder_kg
      aggregate_kg
      tack_coat_l
    """

    mix_rate = 18         
    binder_rate = 82      
    aggregate_rate = 3     
    tack_rate = 45         

    mix_cost = q["mix_weight_kg"] * mix_rate
    binder_cost = q["binder_kg"] * binder_rate
    aggregate_cost = q["aggregate_kg"] * aggregate_rate
    tack_cost = q["tack_coat_l"] * tack_rate

    total = mix_cost + binder_cost + aggregate_cost + tack_cost

    return {
        "mix_cost": round(mix_cost, 2),
        "binder_cost": round(binder_cost, 2),
        "aggregate_cost": round(aggregate_cost, 2),
        "tack_coat_cost": round(tack_cost, 2),
        "total_cost": round(total, 2)
    }


def cost_solar(q):
    return {
        "led_cost":       q["led_units"] * get_price("LED Blinker 200mm"),
        "battery_cost":   q["battery_units"] * get_price("Battery 12V 7Ah"),
        "controller_cost": q["controller_units"] * get_price("Solar Controller"),
        "wiring_cost":    q["wiring_kits"] * get_price("Wiring Kit")
    }


def cost_street(q):
    return {
        "light_cost":   q["lights"] * get_price("LED Street Light 60W"),
        "pole_cost":    q["lights"] * get_price("9m GI Pole"),
        "bracket_cost": q["lights"] * get_price("Street Light Bracket"),
        "concrete_cost": q["concrete_m3"] * get_price("Concrete M20"),
        "cable_cost":    q["cable_m"] * get_price("Cable 2C 2.5sqmm"),
        "earthing_cost": q["lights"] * get_price("Earthing Set")
    }


def cost_marker(q, item_name):
    return {
        "unit_cost": q["unit_count"] * get_price(item_name),
        "concrete_cost": q["concrete_m3"] * get_price("M15 Concrete")
    }


def total_cost(cost_dict):
    return sum(cost_dict.values())
