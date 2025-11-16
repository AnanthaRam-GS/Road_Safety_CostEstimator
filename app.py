import streamlit as st
import pandas as pd
import pdfplumber
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm

from modules.semantic_classifier import classify_intervention
from modules.intervention_mapper import get_intervention_specs
from modules.quantity_engine import (
    compute_sign_quantities,
    compute_longitudinal_quantities,
    compute_ped_crossing_repaint_quantities,
    compute_ped_crossing_install_quantities,
    compute_road_stud_quantities,
    compute_pothole_quantities,
    compute_solar_blinker_quantities,
    compute_street_light_quantities,
    compute_fmm_quantities,
    compute_delineator_quantities
)
from modules.cost_engine import (
    cost_sign,
    cost_longitudinal,
    cost_zebra,
    cost_studs,
    cost_pothole,
    cost_solar,
    cost_street,
    cost_marker,
    total_cost
)
from modules.irc_engine import (
    get_irc_rules,
    validate_against_irc,
    generate_engineering_note
)
from modules.output_engine import (
    export_json,
    create_summary
)

st.set_page_config(
    page_title="Road Safety Estimator",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(
    f"""
    <div style="
        width: 100%;
        padding: 18px 0;
        background: linear-gradient(90deg, #ff8c00, #ff6a00);
        border-radius: 8px;
        margin-bottom: 25px;
        display: flex;
        align-items: center;
        padding-left: 25px;
    ">
        <img src="https://i.imgur.com/CYdJZbb.png" width="55" style="margin-right: 18px;">
        <span style="font-size: 26px; font-weight: 800; color: white; letter-spacing: 0.7px;">
            IIT Madras • Road Safety Material Cost Estimator
        </span>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("""
<style>
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #0d0d0d !important;
}
.issue-card {
    background-color: #1a1a1a;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #333;
    box-shadow: 0px 0px 18px rgba(255,128,0,0.15);
    margin-bottom: 25px;
}
.badge {
    padding: 6px 12px;
    border-radius: 10px;
    font-size: 13px;
    font-weight: 600;
}
.badge-green { background: #0f5132; color: #d1fae5; }
.badge-blue { background: #1e40af; color: #dbeafe; }
.badge-red { background: #7f1d1d; color: #fee2e2; }

.center-box {
    background-color: #1f2937;
    padding: 40px;
    border-radius: 12px;
    border: 1px solid #374151;
    width: 65%;
    margin-left: auto;
    margin-right: auto;
    text-align: center;
    box-shadow: 0px 0px 18px rgba(255,128,0,0.15);
    margin-bottom: 30px;
}
.stDownloadButton button, .stButton>button {
    background-color: #ff7b00 !important;
    color: white !important;
    border-radius: 8px !important;
    border: none;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("### ⬇️ Output")
st.sidebar.markdown('<div class="sidebar-box">Your reports will appear here.</div>', unsafe_allow_html=True)

st.markdown('<div class="center-box">', unsafe_allow_html=True)

st.markdown("## Upload Road Safety Report (PDF)")
uploaded = st.file_uploader("", type="pdf")

col1, col2 = st.columns(2)
with col1:
    default_curve_length = st.number_input("Road/Curve Length (m)", value=200)
with col2:
    default_corridor_length = st.number_input("Street Light Corridor Length (m)", value=400)

st.markdown("</div>", unsafe_allow_html=True)

if not uploaded:
    st.info("Upload a PDF to start analysis.")
    st.stop()

def extract_issues(pdf_file):
    issues = []
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if not text: continue
            for line in text.split("\n"):
                if any(p in line for p in ["➢", "•"]) or line.strip().startswith("-"):
                    cleaned = line.replace("➢","").replace("•","").lstrip("-").strip()
                    if cleaned:
                        issues.append(cleaned)
    return list(dict.fromkeys(issues))

issues = extract_issues(uploaded)

st.markdown("##Extracted Issues")
for i, iss in enumerate(issues):
    st.write(f"**{i+1}. {iss}**")

results = []
st.markdown("## Intervention Assessment")

for issue in issues:

    st.markdown('<div class="issue-card">', unsafe_allow_html=True)
    st.markdown(f"### Issue: **{issue}**")

    intervention = classify_intervention(issue)
    specs = get_intervention_specs(intervention)
    category = specs["category"]
    irc = get_irc_rules(intervention)

    st.markdown(
        f"""
        <span class="badge badge-green">Intervention: {intervention}</span>
        <span class="badge badge-blue">Category: {category}</span>
        """,
        unsafe_allow_html=True
    )

    # Quantity & Cost Logic — unchanged
    if category == "sign":
        q = compute_sign_quantities(specs)
        cost = cost_sign(q)

    elif intervention == "Longitudinal Marking Repainting":
        q = compute_longitudinal_quantities(length_m=default_curve_length)
        cost = cost_longitudinal(q)

    elif intervention == "Pedestrian Crossing Sign":
        q = compute_sign_quantities(specs)
        cost = cost_sign(q)

    elif intervention == "Pedestrian Crossing Repainting":
        q = compute_ped_crossing_repaint_quantities()
        cost = cost_zebra(q)

    elif intervention == "Pedestrian Crossing Installation":
        q = compute_ped_crossing_install_quantities()
        cost = cost_zebra(q)

    elif intervention == "Road Stud Installation" or "stud" in intervention.lower():
        q = compute_road_stud_quantities(length_m=default_curve_length)
        cost = cost_studs(q)

    elif intervention == "Pothole Repair":
        q = compute_pothole_quantities(issue_text=issue)
        cost = cost_pothole(q)

    elif intervention == "Solar Blinker Repair":
        q = compute_solar_blinker_quantities()
        cost = cost_solar(q)

    elif intervention == "Street Lighting Installation":
        q = compute_street_light_quantities(length_m=default_corridor_length)
        cost = cost_street(q)

    elif intervention == "FMM Installation":
        q = compute_fmm_quantities(length_m=default_curve_length)
        cost = cost_marker(q, "FMM Body")

    elif intervention == "Delineator Installation":
        q = compute_delineator_quantities(length_m=default_curve_length)
        cost = cost_marker(q, "Delineator")

    else:
        st.error("Unknown or unsupported intervention.")
        st.markdown("</div>", unsafe_allow_html=True)
        continue

    violations = validate_against_irc(intervention, q)
    if violations:
        st.markdown('<span class="badge badge-red">IRC Non-Compliance</span>', unsafe_allow_html=True)

    t_cost = total_cost(cost)
    st.metric("Total Material Cost", f"₹ {t_cost:,.2f}")

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Quantities", "Cost Breakdown", "IRC Reference", "Engineering Note"])

    with tab1: st.json(q)
    with tab2: st.json(cost)
    with tab3: st.json(irc)
    with tab4: st.write(generate_engineering_note(intervention))

    st.markdown("</div>", unsafe_allow_html=True)

    results.append({
        "Issue": issue,
        "Intervention": intervention,
        "Quantities": q,
        "Cost Breakdown": cost,
        "Total Cost": t_cost,
        "IRC Code": irc.get("irc_code", ""),
        "Clause": irc.get("clause", ""),
        "IRC Description": irc.get("description", "")
    })

st.markdown("## Project Summary")
summary = create_summary(results)
st.json(summary)
df = pd.DataFrame(results)

def generate_pdf(results):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    y = height - 2*cm

    c.setFont("Helvetica-Bold", 18)
    c.setFillColorRGB(1, 0.45, 0)
    c.drawString(2*cm, y, "Road Safety Intervention Report (Stylish Orange)")
    y -= 1.5*cm

    c.setFont("Helvetica", 11)
    c.setFillColorRGB(1,1,1)

    for r in results:
        c.setFont("Helvetica-Bold", 13)
        c.setFillColorRGB(1, 0.45, 0)
        c.drawString(2*cm, y, f"Issue: {r['Issue']}")
        y -= 0.7*cm

        c.setFont("Helvetica", 11)
        c.setFillColorRGB(1,1,1)
        c.drawString(2*cm, y, f"Intervention: {r['Intervention']}")
        y -= 0.5*cm

        c.drawString(2*cm, y, f"Total Cost: ₹ {r['Total Cost']:,.2f}")
        y -= 0.5*cm

        c.drawString(2*cm, y, f"IRC: {r['IRC Code']} | Clause {r['Clause']}")
        y -= 0.7*cm

        if y < 3*cm:
            c.showPage()
            y = height - 2*cm

    c.save()
    buffer.seek(0)
    return buffer

pdf_data = generate_pdf(results)


st.sidebar.download_button(
    "Download JSON Output",
    export_json(results).encode("utf-8"),
    file_name="road_safety_output.json"
)

st.sidebar.download_button(
    "Download Excel Report",
    df.to_csv(index=False).encode("utf-8"),
    file_name="road_safety_report.csv"
)
