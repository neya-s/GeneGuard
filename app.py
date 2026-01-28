import streamlit as st
import pandas as pd
from datetime import datetime

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="GeneGuard - Hereditary Risk Prediction",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded")
st.markdown("""
<style>
/* FIX STREAMLIT SELECTBOX DROPDOWN VISIBILITY */

[data-baseweb="popover"] {
    background-color: white !important;
}

[data-baseweb="popover"] * {
    background-color: white !important;
    color: #1e293b !important;
}

[data-baseweb="menu"] {
    background-color: white !important;
}

[data-baseweb="menu"] ul {
    background-color: white !important;
}

[data-baseweb="menu"] li {
    background-color: white !important;
    color: #1e293b !important;
}

[data-baseweb="menu"] li:hover {
    background-color: #f1f5f9 !important;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
/* FIX STREAMLIT EXPANDER (BLACK BAR ISSUE) */

div[data-testid="stExpander"] summary {
    background-color: white !important;
    color: #1e293b !important;
    border-radius: 8px !important;
}

div[data-testid="stExpander"] summary:hover {
    background-color: #f1f5f9 !important;
}

div[data-testid="stExpander"] svg {
    fill: #1e293b !important;
}

div[data-testid="stExpander"] {
    background-color: white !important;
    border: 1px solid #e5e7eb !important;
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)


# ============================================================================
# CUSTOM CSS - ENHANCED HEALTHCARE UI WITH BETTER READABILITY
# ============================================================================

st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main background with subtle gradient */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Main content area - white card effect */
    .block-container {
        padding: 2rem 3rem;
        background: white;
        border-radius: 20px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        margin-top: 2rem;
        margin-bottom: 2rem;
    }
    
    /* Animated gradient header */
    .main-header {
        text-align: center;
        padding: 3rem 2rem;
        background: linear-gradient(-45deg, #667eea, #764ba2, #f093fb, #4facfe);
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
        color: white;
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4);
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .main-title {
        font-size: 3.5rem;
        font-weight: 800;
        margin: 0;
        color: white;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        letter-spacing: -1px;
    }
    
    .main-subtitle {
        font-size: 1.3rem;
        font-weight: 400;
        margin-top: 1rem;
        color: rgba(255, 255, 255, 0.95);
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
    }
    
    /* Section headers with icons */
    .section-header {
        color: #2d3748;
        font-size: 2rem;
        font-weight: 700;
        margin-top: 2.5rem;
        margin-bottom: 1.5rem;
        padding-bottom: 0.75rem;
        border-bottom: 3px solid #667eea;
        background: linear-gradient(90deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    /* Info boxes with modern design */
    .info-box {
        background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        border-left: 5px solid #667eea;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        color: #2d3748;
        font-size: 1rem;
        line-height: 1.7;
    }
    
    .info-box-blue {
        background: linear-gradient(135deg, #ebf4ff 0%, #dbeafe 100%);
        border-left: 5px solid #3b82f6;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.15);
        color: #1e3a8a;
        font-size: 1rem;
        line-height: 1.7;
    }
    
    .info-box-green {
        background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
        border-left: 5px solid #10b981;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.15);
        color: #065f46;
        font-size: 1rem;
        line-height: 1.7;
    }
    
    /* Risk display boxes - larger and more prominent */
    .risk-high {
        background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
        border: 3px solid #ef4444;
        padding: 2.5rem;
        border-radius: 20px;
        margin: 1.5rem 0;
        box-shadow: 0 10px 30px rgba(239, 68, 68, 0.25);
        transition: transform 0.3s ease;
    }
    
    .risk-high:hover {
        transform: translateY(-5px);
    }
    
    .risk-moderate {
        background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
        border: 3px solid #f59e0b;
        padding: 2.5rem;
        border-radius: 20px;
        margin: 1.5rem 0;
        box-shadow: 0 10px 30px rgba(245, 158, 11, 0.25);
        transition: transform 0.3s ease;
    }
    
    .risk-moderate:hover {
        transform: translateY(-5px);
    }
    
    .risk-low {
        background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%);
        border: 3px solid #10b981;
        padding: 2.5rem;
        border-radius: 20px;
        margin: 1.5rem 0;
        box-shadow: 0 10px 30px rgba(16, 185, 129, 0.25);
        transition: transform 0.3s ease;
    }
    
    .risk-low:hover {
        transform: translateY(-5px);
    }
    
    /* Confidence box with gradient */
    .confidence-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2.5rem;
        border-radius: 20px;
        text-align: center;
        margin: 1.5rem 0;
        box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4);
        transition: transform 0.3s ease;
    }
    
    .confidence-box:hover {
        transform: translateY(-5px);
    }
    
    .confidence-score {
        font-size: 4rem;
        font-weight: 800;
        margin: 1rem 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    /* Explanation box */
    .explanation-box {
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
        border: 2px solid #cbd5e1;
        padding: 2rem;
        border-radius: 15px;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        color: #1e293b;
        font-size: 1.05rem;
        line-height: 1.8;
    }
    
    /* Disclaimer with pulse animation */
    .disclaimer-box {
        background: linear-gradient(135deg, #fff7ed 0%, #fed7aa 100%);
        border: 3px solid #f97316;
        padding: 2rem;
        border-radius: 15px;
        margin: 2rem 0;
        box-shadow: 0 8px 25px rgba(249, 115, 22, 0.2);
        animation: pulse-border 2s infinite;
        color: #7c2d12;
        font-size: 1rem;
        line-height: 1.7;
    }
    
    @keyframes pulse-border {
        0%, 100% { box-shadow: 0 8px 25px rgba(249, 115, 22, 0.2); }
        50% { box-shadow: 0 8px 35px rgba(249, 115, 22, 0.4); }
    }
    
    /* Step indicator with modern badge */
    .step-indicator {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.75rem 1.5rem;
        border-radius: 25px;
        display: inline-block;
        font-weight: 700;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        font-size: 1rem;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
        border-right: 3px solid #e2e8f0;
    }
    
    [data-testid="stSidebar"] h3 {
        color: #1e293b;
        font-weight: 700;
        font-size: 1.3rem;
    }
    
    /* Button styling - more prominent */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 1.2rem;
        font-weight: 700;
        padding: 1rem 2rem;
        border: none;
        border-radius: 12px;
        margin-top: 1.5rem;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #5568d3 0%, #653a8a 100%);
        transform: translateY(-3px);
        box-shadow: 0 12px 28px rgba(102, 126, 234, 0.5);
    }
    
    /* FIX SELECTBOX - MAKE TEXT VISIBLE */
    .stSelectbox label {
        color: #1e293b !important;
        font-weight: 600 !important;
        font-size: 1.05rem !important;
    }
    
    .stSelectbox > div > div {
        background-color: white !important;
        color: #1e293b !important;
    }
    
    .stSelectbox [data-baseweb="select"] {
        background-color: white !important;
    }
    
    .stSelectbox [data-baseweb="select"] > div {
        background-color: white !important;
        color: #1e293b !important;
        font-weight: 500 !important;
    }
    
    /* Dropdown menu items */
    [data-baseweb="menu"] {
        background-color: white !important;
    }
    
    [data-baseweb="menu"] > ul > li {
        background-color: white !important;
        color: #1e293b !important;
    }
    
    [data-baseweb="menu"] > ul > li:hover {
        background-color: #f1f5f9 !important;
    }
    
    /* Radio buttons - MAKE TEXT VISIBLE */
    .stRadio label {
        color: #1e293b !important;
        font-weight: 600 !important;
        font-size: 1.05rem !important;
    }
    
    .stRadio > div {
        background: #f8fafc;
        padding: 1rem;
        border-radius: 10px;
        border: 2px solid #e2e8f0;
    }
    
    .stRadio > div > label > div {
        color: #1e293b !important;
        font-weight: 500 !important;
    }
    
    .stRadio > div > label > div > p {
        color: #1e293b !important;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
        border-radius: 10px;
        font-weight: 600;
        font-size: 1.1rem;
        color: #1e293b;
        padding: 1rem;
        border: 2px solid #cbd5e1;
    }
    
    /* Footer styling */
    .footer {
        text-align: center;
        color: #64748b;
        padding: 3rem 0;
        margin-top: 4rem;
        border-top: 2px solid #e2e8f0;
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
        border-radius: 15px;
    }
    
    /* Improved text readability */
    p, li, span, div {
        color: #1e293b;
        line-height: 1.7;
    }
    
    strong {
        color: #0f172a;
        font-weight: 700;
    }
    
    /* Checkbox styling */
    .stCheckbox {
        background: #f8fafc;
        padding: 1rem;
        border-radius: 10px;
        border: 2px solid #e2e8f0;
    }
    
    .stCheckbox label {
        color: #1e293b !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
    }
    
    .stCheckbox label span {
        color: #1e293b !important;
    }
    
    /* Metric cards */
    [data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 800;
        color: #667eea;
    }
    
    /* Download button */
    .stDownloadButton>button {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        font-weight: 700;
        border-radius: 10px;
        padding: 0.75rem 1.5rem;
        border: none;
        box-shadow: 0 6px 20px rgba(16, 185, 129, 0.3);
    }
    
    .stDownloadButton>button:hover {
        background: linear-gradient(135deg, #059669 0%, #047857 100%);
        transform: translateY(-2px);
    }
    
    /* Text input styling */
    .stTextInput > label {
        color: #1e293b !important;
        font-weight: 600 !important;
        font-size: 1.05rem !important;
    }
    
    .stTextInput input {
        color: #1e293b !important;
        background-color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# DISEASE KNOWLEDGE BASE
# ============================================================================

DISEASE_DATABASE = {
    "Sickle Cell Disease": {
        "inheritance": "Autosomal Recessive",
        "description": "Blood disorder causing abnormal hemoglobin and painful episodes",
        "carrier_frequency": {"Africa": 0.08, "Middle East": 0.05, "South Asia": 0.03, "Default": 0.01},
        "gender_linked": False,
        "severity": "High"
    },
    "Cystic Fibrosis": {
        "inheritance": "Autosomal Recessive",
        "description": "Affects lungs and digestive system with thick mucus production",
        "carrier_frequency": {"Europe": 0.04, "North America": 0.03, "Default": 0.01},
        "gender_linked": False,
        "severity": "High"
    },
    "Thalassemia": {
        "inheritance": "Autosomal Recessive",
        "description": "Blood disorder affecting hemoglobin production and oxygen transport",
        "carrier_frequency": {"South Asia": 0.10, "Middle East": 0.08, "Southeast Asia": 0.09, "Default": 0.02},
        "gender_linked": False,
        "severity": "Moderate to High"
    },
    "Hemophilia A": {
        "inheritance": "X-Linked Recessive",
        "description": "Blood clotting disorder causing prolonged bleeding",
        "carrier_frequency": {"Default": 0.0001},
        "gender_linked": True,
        "severity": "High"
    },
    "Duchenne Muscular Dystrophy": {
        "inheritance": "X-Linked Recessive",
        "description": "Progressive muscle degeneration and weakness",
        "carrier_frequency": {"Default": 0.0001},
        "gender_linked": True,
        "severity": "High"
    },
    "Huntington's Disease": {
        "inheritance": "Autosomal Dominant",
        "description": "Progressive brain disorder affecting movement and cognition",
        "carrier_frequency": {"Default": 0.0001},
        "gender_linked": False,
        "severity": "High"
    },
    "Phenylketonuria (PKU)": {
        "inheritance": "Autosomal Recessive",
        "description": "Metabolic disorder affecting amino acid processing",
        "carrier_frequency": {"Europe": 0.02, "North America": 0.02, "Default": 0.01},
        "gender_linked": False,
        "severity": "Moderate"
    },
    "Marfan Syndrome": {
        "inheritance": "Autosomal Dominant",
        "description": "Connective tissue disorder affecting heart, eyes, and skeleton",
        "carrier_frequency": {"Default": 0.0001},
        "gender_linked": False,
        "severity": "Moderate to High"
    }
}

# ============================================================================
# RISK CALCULATION ENGINE
# ============================================================================

def get_carrier_frequency(disease, region):
    """Retrieve population carrier frequency for disease and region"""
    disease_data = DISEASE_DATABASE.get(disease, {})
    frequencies = disease_data.get("carrier_frequency", {})
    return frequencies.get(region, frequencies.get("Default", 0.01))


def calculate_risk_score(disease, patient_mutation, father_carrier, mother_carrier, 
                         gender, region):
    """
    Rule-based weighted risk scoring system (0-100 scale)
    Returns: (risk_score, confidence, explanation_components)
    """
    
    disease_info = DISEASE_DATABASE.get(disease, {})
    inheritance = disease_info.get("inheritance", "Unknown")
    is_gender_linked = disease_info.get("gender_linked", False)
    carrier_freq = get_carrier_frequency(disease, region)
    
    risk_score = 0
    confidence = 100
    explanation = []
    
    # Patient has mutation - highest priority
    if patient_mutation == "Yes":
        if inheritance == "Autosomal Dominant":
            risk_score = 95
            explanation.append("✓ Patient has mutation for autosomal dominant condition → 95% risk of being affected")
        elif inheritance == "Autosomal Recessive":
            risk_score = 90
            explanation.append("✓ Patient has mutation for autosomal recessive condition → 90% risk (may be carrier or affected)")
        elif inheritance == "X-Linked Recessive":
            if gender == "Male":
                risk_score = 95
                explanation.append("✓ Male patient with X-linked mutation → 95% risk (hemizygous state)")
            else:
                risk_score = 50
                explanation.append("✓ Female patient with X-linked mutation → 50% risk (carrier, may have mild symptoms)")
        confidence = 95
        explanation.append("🎯 High confidence: genetic testing confirmed mutation presence")
        return risk_score, confidence, explanation
    
    # Autosomal Recessive Inheritance
    if inheritance == "Autosomal Recessive":
        
        if father_carrier == "Yes" and mother_carrier == "Yes":
            risk_score = 25
            explanation.append("✓ Both parents are confirmed carriers")
            explanation.append("📊 25% risk based on Mendelian inheritance (1 in 4 chance)")
            explanation.append("📌 25% affected, 50% carrier, 25% unaffected distribution")
            confidence = 90
        
        elif (father_carrier == "Yes" and mother_carrier == "Unknown") or \
             (father_carrier == "Unknown" and mother_carrier == "Yes"):
            risk_score = carrier_freq * 25
            explanation.append(f"✓ One parent is confirmed carrier, other parent status unknown")
            explanation.append(f"📊 {risk_score:.1f}% risk calculated using population carrier frequency")
            explanation.append(f"🌍 Population carrier frequency in {region}: {carrier_freq*100:.1f}%")
            confidence = 60
        
        elif father_carrier == "Unknown" and mother_carrier == "Unknown":
            risk_score = (carrier_freq ** 2) * 25
            explanation.append(f"⚠️ Both parents have unknown carrier status")
            explanation.append(f"📊 {risk_score:.2f}% risk based on population-level carrier frequency")
            explanation.append(f"🌍 Estimated using {region} carrier rate: {carrier_freq*100:.1f}%")
            confidence = 40
        
        elif (father_carrier == "No" and mother_carrier == "Yes") or \
             (father_carrier == "Yes" and mother_carrier == "No"):
            risk_score = 0
            explanation.append("✓ One parent is carrier, one is confirmed non-carrier")
            explanation.append("📊 0% risk of disease (patient may be carrier with 50% probability)")
            confidence = 85
        
        elif father_carrier == "No" and mother_carrier == "No":
            risk_score = 0.1
            explanation.append("✓ Both parents are confirmed non-carriers")
            explanation.append("📊 <0.1% risk (only from rare de novo mutations)")
            confidence = 95
    
    # X-Linked Recessive Inheritance
    elif inheritance == "X-Linked Recessive":
        
        if gender == "Male":
            if mother_carrier == "Yes":
                risk_score = 50
                explanation.append("✓ Male patient with confirmed carrier mother")
                explanation.append("📊 50% risk (males only need one X chromosome copy)")
                confidence = 85
            elif mother_carrier == "Unknown":
                risk_score = carrier_freq * 50
                explanation.append(f"⚠️ Male patient with unknown mother carrier status")
                explanation.append(f"📊 {risk_score:.2f}% risk based on population frequency")
                explanation.append(f"🌍 Population carrier frequency: {carrier_freq*100:.3f}%")
                confidence = 45
            else:
                risk_score = 0.1
                explanation.append("✓ Male with confirmed non-carrier mother")
                explanation.append("📊 <0.1% risk (only from de novo mutations)")
                confidence = 90
        
        elif gender == "Female":
            if mother_carrier == "Yes" and father_carrier == "Yes":
                risk_score = 50
                explanation.append("✓ Female with both parents affected/carrier")
                explanation.append("📊 50% risk of being affected (needs two X copies)")
                confidence = 85
            elif mother_carrier == "Yes" and father_carrier == "Unknown":
                risk_score = carrier_freq * 50
                explanation.append(f"⚠️ Female with carrier mother, unknown father")
                explanation.append(f"📊 {risk_score:.3f}% risk of being affected")
                confidence = 50
            elif mother_carrier == "Yes" and father_carrier == "No":
                risk_score = 2
                explanation.append("✓ Female with carrier mother, unaffected father")
                explanation.append("📊 ~2% risk of being affected (likely carrier)")
                confidence = 75
            else:
                risk_score = (carrier_freq ** 2) * 50
                explanation.append(f"⚠️ Female with unknown/non-carrier parents")
                explanation.append(f"📊 {risk_score:.4f}% risk (very low)")
                confidence = 35
    
    # Autosomal Dominant Inheritance
    elif inheritance == "Autosomal Dominant":
        
        if father_carrier == "Yes" or mother_carrier == "Yes":
            risk_score = 50
            explanation.append("✓ One parent has dominant mutation")
            explanation.append("📊 50% risk (only one copy needed for disease)")
            confidence = 90
        elif father_carrier == "Unknown" or mother_carrier == "Unknown":
            risk_score = carrier_freq * 50
            explanation.append(f"⚠️ Parent status unknown for dominant condition")
            explanation.append(f"📊 {risk_score:.3f}% risk based on population frequency")
            explanation.append(f"🌍 Population frequency: {carrier_freq*100:.3f}%")
            confidence = 40
        else:
            risk_score = 0.5
            explanation.append("✓ Both parents unaffected")
            explanation.append("📊 <0.5% risk (only from de novo mutations)")
            confidence = 85
    
    return risk_score, confidence, explanation


def classify_risk(risk_score):
    """Classify risk level based on score"""
    if risk_score >= 20:
        return "High", "risk-high", "#ef4444"
    elif risk_score >= 5:
        return "Moderate", "risk-moderate", "#f59e0b"
    else:
        return "Low", "risk-low", "#10b981"


# ============================================================================
# SIMULATION FUNCTIONS
# ============================================================================

def simulate_genetic_markers(disease, enable_simulation):
    """Educational simulation of genetic marker presence"""
    if not enable_simulation:
        return None
    
    disease_info = DISEASE_DATABASE.get(disease, {})
    inheritance = disease_info.get("inheritance", "Unknown")
    
    simulation_data = {
        "simulation_enabled": True,
        "inheritance_type": inheritance,
        "markers": []
    }
    
    if inheritance == "Autosomal Recessive":
        simulation_data["markers"] = [
            {"name": "Chromosome 11 - Beta-globin gene region", "status": "Normal variant detected"},
            {"name": "Chromosome 11 - HBB gene mutation site", "status": "Wild-type allele present"},
            {"name": "CFTR gene - Exon 10", "status": "No pathogenic variants"}
        ]
    elif inheritance == "X-Linked Recessive":
        simulation_data["markers"] = [
            {"name": "X Chromosome - Factor VIII gene", "status": "Normal coagulation profile"},
            {"name": "X Chromosome - DMD gene region", "status": "Wild-type dystrophin gene"},
            {"name": "Hemizygous region analysis", "status": "No deletions detected"}
        ]
    elif inheritance == "Autosomal Dominant":
        simulation_data["markers"] = [
            {"name": "Chromosome 4 - HTT gene region", "status": "Normal CAG repeat count (18 repeats)"},
            {"name": "Chromosome 4 - Huntingtin protein", "status": "Normal polyglutamine length"},
            {"name": "FBN1 gene - Fibrillin analysis", "status": "No pathogenic variants"}
        ]
    
    return simulation_data


# ============================================================================
# MAIN APPLICATION
# ============================================================================

# Animated Header
st.markdown("""
<div class='main-header'>
    <h1 class='main-title'>🧬 GeneGuard</h1>
    <p class='main-subtitle'>Preventive Hereditary Risk Prediction Platform</p>
    <p class='main-subtitle' style='font-size: 1rem; margin-top: 0.75rem; opacity: 0.95;'>
        AI-Inspired | Rule-Based | Explainable | Privacy-First
    </p>
</div>
""", unsafe_allow_html=True)

# ============================================================================
# SIDEBAR
# ============================================================================

with st.sidebar:
    st.markdown("### 📋 About GeneGuard")
    st.markdown("""
    <div class='info-box'>
        <p style='margin: 0; font-size: 0.95rem; line-height: 1.6;'>
        <strong style='color: #667eea;'>GeneGuard</strong> is an educational platform that estimates hereditary 
        disease risk using family genetic history and population genetics principles.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### ✨ Key Features")
    st.markdown("""
    <ul style='line-height: 1.8; color: #1e293b;'>
        <li>🧬 Mendelian inheritance modeling</li>
        <li>📊 Population genetics integration</li>
        <li>🎯 Explainable AI reasoning</li>
        <li>🔒 Privacy-first design</li>
        <li>📈 Confidence-aware predictions</li>
    </ul>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### ⚠️ Important Notice")
    st.markdown("""
    <div class='disclaimer-box' style='font-size: 0.9rem; padding: 1.25rem;'>
        <p style='margin: 0 0 0.75rem 0; color: #7c2d12;'><strong>Educational Tool Only</strong></p>
        <ul style='margin: 0; padding-left: 1.5rem; color: #7c2d12;'>
            <li>Not a medical diagnostic tool</li>
            <li>Not a substitute for genetic counseling</li>
            <li>No real DNA data collected</li>
            <li>Simulations are educational</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### ✅ User Consent")
    consent = st.checkbox(
        "I understand this is an educational tool and consent to use it for risk assessment purposes only.",
        value=False
    )
    
    if not consent:
        st.error("⚠️ Consent required to proceed")
    
    st.markdown("---")
    
    st.markdown("""
    <div style='text-align: center; font-size: 0.8rem; color: #64748b; margin-top: 2rem;'>
        <p style='margin: 0.25rem 0;'><strong>GeneGuard v2.0</strong></p>
        <p style='margin: 0.25rem 0;'>Academic Demonstration</p>
        <p style='margin: 0.25rem 0;'>© 2025</p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# MAIN CONTENT
# ============================================================================

if not consent:
    st.markdown("""
    <div class='info-box-blue' style='text-align: center; padding: 3rem; margin-top: 3rem;'>
        <h2 style='color: #1e40af; margin-top: 0;'>👆 Consent Required</h2>
        <p style='margin-bottom: 0; font-size: 1.1rem; color: #1e3a8a;'>
            Please read the disclaimer in the sidebar and provide consent to begin your risk assessment.
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# Initialize session state
if 'analysis_complete' not in st.session_state:
    st.session_state.analysis_complete = False

# ============================================================================
# STEP 1: PATIENT & PARENTAL INFORMATION
# ============================================================================

st.markdown("<div class='step-indicator'>📝 Step 1 of 2</div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-header'>Patient & Parental Genetic Information</h2>", unsafe_allow_html=True)

st.markdown("""
<div class='info-box-blue'>
    <p style='margin: 0; font-size: 1.05rem;'>
    <strong>📌 Instructions:</strong> Provide accurate information about patient and parental genetic history. 
    This data will be analyzed using Mendelian inheritance patterns and population genetics.
    </p>
</div>
""", unsafe_allow_html=True)

with st.container():
    col1, col2 = st.columns([3, 2])
    
    with col1:
        disease = st.selectbox(
            "🔬 Select Hereditary Disease",
            ["Select a disease..."] + list(DISEASE_DATABASE.keys()),
            help="Choose the hereditary condition to assess"
        )
    
    with col2:
        if disease != "Select a disease...":
            disease_info = DISEASE_DATABASE[disease]
            st.markdown(f"""
            <div class='info-box' style='margin-top: 1.9rem; padding: 1.25rem;'>
                <p style='margin: 0; font-size: 0.95rem; color: #1e293b;'>
                <strong style='color: #667eea;'>Type:</strong> {disease_info['inheritance']}<br>
                <strong style='color: #667eea;'>Severity:</strong> {disease_info['severity']}<br>
                <strong style='color: #667eea;'>Category:</strong> {disease_info['description'][:30]}...
                </p>
            </div>
            """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("##### 👤 Patient Information")
    patient_mutation = st.radio(
        "Mutation detected in patient?",
        ["No", "Yes"],
        help="Has genetic testing confirmed the mutation?"
    )
    
    gender = st.selectbox(
        "Biological Gender",
        ["Select gender...", "Male", "Female"],
        help="Important for X-linked conditions"
    )

with col2:
    st.markdown("##### 👨 Father's Status")
    father_carrier = st.radio(
        "Father carrier status:",
        ["Unknown", "No", "Yes"],
        help="Is father a known carrier?"
    )
    
    # Optional DNA sequence input for Father
    st.markdown("<p style='color: #1e293b; font-weight: 600; font-size: 0.9rem; margin-top: 1rem;'>Optional: Father's DNA Marker</p>", unsafe_allow_html=True)
    father_dna = st.text_input(
        "Father DNA",
        placeholder="e.g., ATCG...",
        help="Optional: Enter simulated DNA sequence for educational purposes",
        label_visibility="collapsed"
    )

with col3:
    st.markdown("##### 👩 Mother's Status")
    mother_carrier = st.radio(
        "Mother carrier status:",
        ["Unknown", "No", "Yes"],
        help="Is mother a known carrier?"
    )
    
    # Optional DNA sequence input for Mother
    st.markdown("<p style='color: #1e293b; font-weight: 600; font-size: 0.9rem; margin-top: 1rem;'>Optional: Mother's DNA Marker</p>", unsafe_allow_html=True)
    mother_dna = st.text_input(
        "Mother DNA",
        placeholder="e.g., ATCG...",
        help="Optional: Enter simulated DNA sequence for educational purposes",
        label_visibility="collapsed"
    )

st.markdown("<br>", unsafe_allow_html=True)

# Child/Patient DNA input
st.markdown("##### 👶 Patient's DNA Marker (Optional)")
patient_dna = st.text_input(
    "Patient DNA Sequence",
    placeholder="e.g., ATCGATCG... (Optional educational DNA marker)",
    help="Optional: Enter simulated DNA sequence for educational purposes"
)

if patient_dna or father_dna or mother_dna:
    st.markdown("""
    <div class='info-box-green'>
        <p style='margin: 0; font-size: 0.9rem;'>
        <strong>🧬 DNA Input Note:</strong> These DNA sequences are for educational simulation only. 
        They do not represent real genetic testing and are not stored or analyzed in any clinical capacity.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

region = st.selectbox(
    "🌍 Geographic Region / Ancestry",
    [
        "Select region...",
        "North America",
        "South America",
        "Europe",
        "Africa",
        "Middle East",
        "South Asia",
        "East Asia",
        "Southeast Asia",
        "Oceania"
    ],
    help="Carrier frequencies vary by geographic ancestry"
)

st.markdown("<br>", unsafe_allow_html=True)
st.divider()

# ============================================================================
# STEP 2: GENETIC SIMULATION
# ============================================================================

st.markdown("<div class='step-indicator'>🧪 Step 2 of 2 (Optional)</div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-header'>Educational Genetic Simulation</h2>", unsafe_allow_html=True)

st.markdown("""
<div class='info-box-green'>
    <p style='margin: 0; font-size: 1.05rem;'>
    <strong>🔬 Educational Feature:</strong> Enable this simulation to visualize theoretical genetic markers. 
    <strong style='color: #065f46;'>No actual DNA is collected or analyzed.</strong> 
    This is purely for educational demonstration.
    </p>
</div>
""", unsafe_allow_html=True)

enable_simulation = st.checkbox(
    "✅ Enable Educational Genetic Marker Simulation",
    value=False
)

if enable_simulation:
    st.markdown("""
    <div class='info-box-blue'>
        <h4 style='margin-top: 0; color: #1e40af; font-size: 1.15rem;'>🔒 Privacy & Simulation Notice</h4>
        <ul style='margin-bottom: 0; font-size: 1rem; line-height: 1.8; color: #1e3a8a;'>
            <li><strong>No real DNA data is collected, stored, or analyzed</strong></li>
            <li>Markers are computer-generated for educational purposes</li>
            <li>Does not replace actual clinical genetic testing</li>
            <li>All simulations are based on theoretical models</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.divider()

# ============================================================================
# ANALYZE BUTTON
# ============================================================================

st.markdown("<br>", unsafe_allow_html=True)

can_analyze = (
    disease != "Select a disease..." and 
    gender != "Select gender..." and 
    region != "Select region..."
)

if not can_analyze:
    st.markdown("""
    <div class='info-box' style='text-align: center; padding: 2rem;'>
        <h4 style='color: #667eea; margin-top: 0;'>⚠️ Incomplete Information</h4>
        <p style='margin-bottom: 0; font-size: 1.05rem; color: #2d3748;'>
        Please complete all required fields in <strong>Step 1</strong> before analyzing hereditary risk.
        </p>
    </div>
    """, unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    if st.button("🔬 Analyze Hereditary Risk", disabled=not can_analyze):
        st.session_state.analysis_complete = True
        st.rerun()

st.markdown("<br><br>", unsafe_allow_html=True)

# ============================================================================
# RESULTS DISPLAY
# ============================================================================

if st.session_state.analysis_complete and can_analyze:
    
    st.divider()
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Calculate risk
    risk_score, confidence, explanation = calculate_risk_score(
        disease, patient_mutation, father_carrier, mother_carrier, gender, region
    )
    
    risk_level, risk_class, risk_color = classify_risk(risk_score)
    simulation_results = simulate_genetic_markers(disease, enable_simulation)
    
    # Results header
    st.markdown("<h2 class='section-header'>📊 Risk Assessment Results</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([2.5, 1.5])
    
    with col1:
        icon = "🔴" if risk_level == "High" else "🟡" if risk_level == "Moderate" else "🟢"
        st.markdown(f"""
        <div class='{risk_class}'>
            <h2 style='margin: 0; color: {risk_color}; font-size: 2rem;'>{icon} {risk_level} Risk Level</h2>
            <h1 style='margin: 1.5rem 0; font-size: 4.5rem; font-weight: 800; color: {risk_color};'>{risk_score:.2f}%</h1>
            <p style='margin: 0; font-size: 1.15rem; color: #1e293b; font-weight: 500;'>
                Hereditary Risk Probability<br>
                <em style='font-size: 1rem; opacity: 0.8;'>Based on {DISEASE_DATABASE[disease]['inheritance']} inheritance</em>
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class='confidence-box'>
            <h4 style='margin: 0; font-size: 1.1rem; opacity: 0.95;'>Confidence Score</h4>
            <div class='confidence-score'>{confidence}%</div>
            <p style='margin: 0; font-size: 1rem; opacity: 0.9;'>
                Based on data completeness
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Display DNA inputs if provided
    if patient_dna or father_dna or mother_dna:
        st.markdown("<h3 class='section-header' style='font-size: 1.5rem;'>🧬 Submitted DNA Markers (Educational)</h3>", unsafe_allow_html=True)
        
        dna_col1, dna_col2, dna_col3 = st.columns(3)
        
        with dna_col1:
            if father_dna:
                st.markdown(f"""
                <div class='info-box'>
                    <p style='margin: 0;'><strong>👨 Father's DNA:</strong><br>
                    <code style='color: #667eea;'>{father_dna[:50]}{'...' if len(father_dna) > 50 else ''}</code></p>
                </div>
                """, unsafe_allow_html=True)
        
        with dna_col2:
            if mother_dna:
                st.markdown(f"""
                <div class='info-box'>
                    <p style='margin: 0;'><strong>👩 Mother's DNA:</strong><br>
                    <code style='color: #667eea;'>{mother_dna[:50]}{'...' if len(mother_dna) > 50 else ''}</code></p>
                </div>
                """, unsafe_allow_html=True)
        
        with dna_col3:
            if patient_dna:
                st.markdown(f"""
                <div class='info-box'>
                    <p style='margin: 0;'><strong>👶 Patient's DNA:</strong><br>
                    <code style='color: #667eea;'>{patient_dna[:50]}{'...' if len(patient_dna) > 50 else ''}</code></p>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
    
    # Explainable AI
    st.markdown("<h2 class='section-header'>🧠 Explainable AI: Risk Calculation Breakdown</h2>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='info-box-blue'>
        <p style='margin: 0; font-size: 1.05rem;'>
        <strong>🎯 Transparency:</strong> Every risk calculation is fully explainable. 
        Below is the step-by-step reasoning behind your {:.2f}% risk score.
        </p>
    </div>
    """.format(risk_score), unsafe_allow_html=True)
    
    with st.expander("📖 View Complete Risk Calculation Steps", expanded=True):
        st.markdown("<div class='explanation-box'>", unsafe_allow_html=True)
        
        for i, step in enumerate(explanation, 1):
            st.markdown(f"**Step {i}:** {step}")
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Simulation results
    if simulation_results:
        st.markdown("<h2 class='section-header'>🧪 Simulated Genetic Marker Analysis</h2>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class='info-box-green'>
            <p style='margin: 0; font-size: 1.05rem;'>
            <strong>🔬 Educational Simulation:</strong> The genetic markers below are computer-generated 
            for educational purposes. They represent theoretical analysis of gene regions.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        with st.expander("🧬 View Simulated Genetic Markers", expanded=True):
            st.markdown(f"**Inheritance Pattern:** {simulation_results['inheritance_type']}")
            st.markdown("<br>", unsafe_allow_html=True)
            
            for marker in simulation_results['markers']:
                st.markdown(f"""
                <div class='explanation-box' style='padding: 1.25rem;'>
                    <strong style='color: #667eea; font-size: 1.05rem;'>📍 {marker['name']}</strong><br>
                    <span style='font-size: 1rem; color: #1e293b;'>Status: <em style='color: #10b981;'>{marker['status']}</em></span>
                </div>
                """, unsafe_allow_html=True)
            
            st.warning("⚠️ **Reminder:** Simulated markers for educational purposes only. Real genetic testing requires laboratory analysis.")
        
        st.markdown("<br>", unsafe_allow_html=True)
    
    # Clinical information
    st.markdown("<h2 class='section-header'>📋 Clinical Details & Recommendations</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        with st.expander("🧬 Genetic Profile Details", expanded=True):
            disease_info = DISEASE_DATABASE[disease]
            carrier_freq = get_carrier_frequency(disease, region)
            
            st.markdown(f"""
            <div style='font-size: 1rem; line-height: 1.8; color: #1e293b;'>
                <strong style='color: #667eea;'>Disease:</strong> {disease}<br>
                <strong style='color: #667eea;'>Inheritance:</strong> {disease_info['inheritance']}<br>
                <strong style='color: #667eea;'>Severity:</strong> {disease_info['severity']}<br>
                <strong style='color: #667eea;'>Carrier Frequency ({region}):</strong> {carrier_freq*100:.2f}%<br><br>
                <strong style='color: #667eea;'>Patient Mutation:</strong> {patient_mutation}<br>
                <strong style='color: #667eea;'>Gender:</strong> {gender}<br>
                <strong style='color: #667eea;'>Father Status:</strong> {father_carrier}<br>
                <strong style='color: #667eea;'>Mother Status:</strong> {mother_carrier}
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        with st.expander("💡 Clinical Recommendations", expanded=True):
            if risk_level == "High":
                st.markdown("""
                <div style='font-size: 1rem; line-height: 1.8; color: #1e293b;'>
                    <strong style='color: #ef4444;'>⚠️ Immediate Actions:</strong><br>
                    • Schedule genetic counseling<br>
                    • Confirmatory genetic testing<br>
                    • Family cascade screening<br>
                    • Prenatal diagnosis discussion<br>
                    • Specialist referral required
                </div>
                """, unsafe_allow_html=True)
            elif risk_level == "Moderate":
                st.markdown("""
                <div style='font-size: 1rem; line-height: 1.8; color: #1e293b;'>
                    <strong style='color: #f59e0b;'>📋 Recommended Actions:</strong><br>
                    • Genetic counseling advised<br>
                    • Parental carrier screening<br>
                    • Family history documentation<br>
                    • Reproductive planning<br>
                    • Regular monitoring
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div style='font-size: 1rem; line-height: 1.8; color: #1e293b;'>
                    <strong style='color: #10b981;'>✅ Suggested Actions:</strong><br>
                    • Optional genetic counseling<br>
                    • Family history documentation<br>
                    • Educational resources<br>
                    • Standard monitoring<br>
                    • Reassurance provided
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Report download
    st.markdown("<h2 class='section-header'>📄 Preventive Report Generation</h2>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='info-box'>
        <p style='margin: 0; font-size: 1.05rem;'>
        <strong>📥 Download Complete Report:</strong> Generate a comprehensive text report for clinical 
        documentation, academic review, or personal records.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.button("📥 Generate & Download Full Report"):
            
            report_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            report_content = f"""
================================================================================
                    GENEGUARD HEREDITARY RISK ASSESSMENT REPORT
================================================================================

Report Generated: {report_date}
Report ID: GG-{datetime.now().strftime('%Y%m%d%H%M%S')}
Platform Version: GeneGuard v2.0 (Educational Platform)

================================================================================
PATIENT INFORMATION
================================================================================

Disease Assessed:           {disease}
Gender:                     {gender}
Geographic Region:          {region}
Patient Mutation Status:    {patient_mutation}

================================================================================
PARENTAL GENETIC INFORMATION
================================================================================

Father Carrier Status:      {father_carrier}
Mother Carrier Status:      {mother_carrier}

"""
            
            if patient_dna or father_dna or mother_dna:
                report_content += """
================================================================================
DNA MARKERS (EDUCATIONAL - NOT CLINICALLY VALIDATED)
================================================================================

"""
                if father_dna:
                    report_content += f"Father's DNA Marker:  {father_dna}\n"
                if mother_dna:
                    report_content += f"Mother's DNA Marker:  {mother_dna}\n"
                if patient_dna:
                    report_content += f"Patient's DNA Marker: {patient_dna}\n"
                
                report_content += """
NOTE: These DNA sequences are for educational purposes only and do not
represent actual clinical genetic testing results.

"""
            
            report_content += f"""
================================================================================
RISK ASSESSMENT RESULTS
================================================================================

RISK LEVEL:                 {risk_level.upper()}
RISK SCORE:                 {risk_score:.2f}%
CONFIDENCE LEVEL:           {confidence}%

Inheritance Pattern:        {DISEASE_DATABASE[disease]['inheritance']}
Population Carrier Freq:    {get_carrier_frequency(disease, region)*100:.2f}%
Disease Severity:           {DISEASE_DATABASE[disease]['severity']}

================================================================================
EXPLAINABLE AI: RISK CALCULATION REASONING
================================================================================

"""
            
            for i, step in enumerate(explanation, 1):
                report_content += f"Step {i}: {step}\n"
            
            report_content += f"""

================================================================================
CLINICAL RECOMMENDATIONS
================================================================================

Risk Classification: {risk_level}

"""
            
            if risk_level == "High":
                report_content += """
URGENT RECOMMENDATIONS:
- Immediate genetic counseling consultation required
- Confirmatory genetic testing strongly recommended
- Family cascade screening should be initiated
- Discussion of prenatal/preimplantation genetic diagnosis
- Referral to specialist for disease-specific management

"""
            elif risk_level == "Moderate":
                report_content += """
RECOMMENDED ACTIONS:
- Genetic counseling consultation advised
- Consider carrier screening for both parents
- Detailed family history documentation
- Discussion of reproductive planning options
- Regular monitoring and follow-up

"""
            else:
                report_content += """
SUGGESTED ACTIONS:
- Routine genetic counseling (optional)
- Family history documentation recommended
- Educational resources available
- Reassurance regarding low risk profile
- Standard monitoring protocols

"""
            
            if simulation_results:
                report_content += f"""
================================================================================
EDUCATIONAL GENETIC SIMULATION (FOR EDUCATIONAL PURPOSES ONLY)
================================================================================

Simulation Enabled: Yes
Inheritance Type: {simulation_results['inheritance_type']}

Simulated Genetic Markers:
"""
                for marker in simulation_results['markers']:
                    report_content += f"- {marker['name']}: {marker['status']}\n"
                
                report_content += """
NOTE: These markers are simulated for educational purposes only.
No actual DNA data was collected or analyzed.

"""
            
            report_content += f"""
================================================================================
IMPORTANT DISCLAIMER
================================================================================

This risk assessment is for EDUCATIONAL and INFORMATIONAL purposes only.

LIMITATIONS:
- This is NOT a substitute for professional medical advice, diagnosis, or 
  treatment
- Risk calculations are estimates based on population data and Mendelian 
  inheritance patterns
- Individual risk may vary based on factors not captured in this assessment
- ALWAYS consult with a qualified genetic counselor or healthcare provider
- Actual genetic testing is required for definitive carrier status 
  determination
- For clinical decisions, please seek guidance from licensed healthcare 
  professionals

DATA PRIVACY:
- No real genetic data is collected or stored
- All simulations are theoretical and educational
- This platform does not perform actual DNA sequencing
- DNA inputs are for educational demonstration only

================================================================================
ABOUT GENEGUARD
================================================================================

GeneGuard is an educational platform designed to help healthcare professionals,
students, and individuals understand hereditary disease risk based on family 
history and population genetics principles.

Key Features:
- AI-inspired rule-based risk assessment
- Mendelian inheritance modeling
- Population genetics integration
- Explainable AI reasoning
- Privacy-first architecture
- Educational genetic simulations

Platform: Educational Tool (Not for Clinical Diagnostic Use)
Version: 2.0
License: Academic Use Only

For questions, feedback, or to report issues, please consult with a qualified
genetic counselor or healthcare professional.

================================================================================
END OF REPORT
================================================================================
"""
            
            st.download_button(
                label="💾 Download Report (TXT)",
                data=report_content,
                file_name=f"GeneGuard_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain",
                use_container_width=True
            )
            
            st.success("✅ Report generated successfully! Click above to download.")
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Reset button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔄 Start New Assessment", use_container_width=True):
            st.session_state.analysis_complete = False
            st.rerun()

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("<br><br>", unsafe_allow_html=True)
st.divider()

st.markdown("""
<div class='footer'>
    <h3 style='color: #667eea; margin: 0 0 1rem 0; font-size: 1.5rem;'>🧬 GeneGuard v2.0</h3>
    <p style='margin: 0.5rem 0; font-size: 1.1rem; color: #1e293b;'><strong>Preventive Hereditary Risk Prediction Platform</strong></p>
    <p style='margin: 0.5rem 0; font-size: 1rem; color: #475569;'>For Academic & Educational Use Only</p>
    <p style='margin: 1.5rem 0 0.5rem 0; font-size: 0.95rem; color: #64748b; line-height: 1.6;'>
        This application uses Mendelian inheritance principles and population genetics<br>
        to estimate hereditary disease risk for educational purposes.
    </p>
    <p style='margin: 0.5rem 0; font-size: 0.95rem; color: #64748b;'>
        <strong>Not for Clinical Diagnostic Use</strong> | Always verify with professional genetic testing
    </p>
    <p style='margin: 1.5rem 0 0 0; font-size: 0.85rem; color: #94a3b8;'>
        © 2025 GeneGuard | Rule-Based AI System | Privacy-First Architecture
    </p>
</div>
""", unsafe_allow_html=True)