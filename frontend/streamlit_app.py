import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000/api/contracts"

st.set_page_config(page_title="AI Contract Risk Intelligence", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS for enterprise-grade UI
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background-color: #fafbfc;
        padding: 0;
    }
    
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* Hero Section */
    .hero-container {
        text-align: center;
        padding: 4rem 2rem;
        max-width: 800px;
        margin: 0 auto;
    }
    
    .pill-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.5rem 1.25rem;
        border-radius: 50px;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 1.5rem;
        text-transform: uppercase;
    }
    
    .hero-headline {
        font-size: 3.5rem;
        font-weight: 800;
        color: #1a202c;
        line-height: 1.2;
        margin-bottom: 1rem;
    }
    
    .hero-gradient {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .hero-subtext {
        font-size: 1.125rem;
        color: #64748b;
        margin-bottom: 3rem;
        line-height: 1.6;
    }
    
    .upload-container {
        background: white;
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .upload-text {
        font-size: 1rem;
        font-weight: 600;
        color: #1e293b;
        margin-bottom: 1.5rem;
    }
    
    .trust-indicators {
        display: flex;
        justify-content: center;
        gap: 1.5rem;
        font-size: 0.75rem;
        color: #94a3b8;
        margin-top: 2rem;
    }
    
    /* Header Bar */
    .header-bar {
        background: white;
        padding: 1rem 2rem;
        border-radius: 12px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
        margin-bottom: 2rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    
    .header-title {
        font-size: 1.25rem;
        font-weight: 700;
        color: #1e293b;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .status-badge {
        background: #dcfce7;
        color: #166534;
        padding: 0.375rem 0.875rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-right: 1rem;
    }
    
    /* Metric Cards */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
        border: 1px solid #f1f5f9;
        text-align: center;
    }
    
    .metric-label {
        font-size: 0.75rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        font-weight: 600;
        margin-bottom: 0.75rem;
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 800;
        color: #1e293b;
        line-height: 1;
    }
    
    .metric-desc {
        font-size: 0.75rem;
        color: #94a3b8;
        margin-top: 0.5rem;
    }
    
    /* Sidebar Filters */
    .filter-container {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
        margin-bottom: 1.5rem;
    }
    
    .filter-title {
        font-size: 0.875rem;
        font-weight: 700;
        color: #1e293b;
        margin-bottom: 1rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Clause Cards */
    .clause-card {
        background: white;
        padding: 1.75rem;
        border-radius: 12px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
        border: 1px solid #f1f5f9;
        margin-bottom: 1.25rem;
    }
    
    .clause-header {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        margin-bottom: 1.25rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid #f1f5f9;
    }
    
    .clause-title {
        font-size: 1.125rem;
        font-weight: 700;
        color: #1e293b;
    }
    
    .clause-subtitle {
        font-size: 0.875rem;
        color: #64748b;
        margin-top: 0.25rem;
    }
    
    .risk-score-display {
        text-align: right;
    }
    
    .risk-score-number {
        font-size: 2rem;
        font-weight: 800;
        line-height: 1;
    }
    
    .risk-badge {
        display: inline-block;
        padding: 0.375rem 0.875rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        margin-top: 0.5rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .risk-high {
        background: #fee2e2;
        color: #991b1b;
    }
    
    .risk-medium {
        background: #fef3c7;
        color: #92400e;
    }
    
    .risk-low {
        background: #dcfce7;
        color: #166534;
    }
    
    .wording-section {
        margin: 1.25rem 0;
    }
    
    .wording-label {
        font-size: 0.75rem;
        font-weight: 700;
        color: #475569;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.75rem;
    }
    
    .wording-box {
        background: #f8fafc;
        border-left: 4px solid #3b82f6;
        padding: 1.25rem;
        border-radius: 8px;
        font-size: 0.9375rem;
        color: #334155;
        line-height: 1.7;
    }
    
    .insight-box {
        background: #eff6ff;
        border-left: 4px solid #3b82f6;
        padding: 1.25rem;
        border-radius: 8px;
        margin-top: 1.25rem;
    }
    
    .insight-title {
        font-size: 0.875rem;
        font-weight: 700;
        color: #1e40af;
        margin-bottom: 0.75rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .insight-text {
        font-size: 0.9375rem;
        color: #1e3a8a;
        line-height: 1.6;
    }
    
    .rewrite-box {
        background: #f0fdf4;
        border-left: 4px solid #10b981;
        padding: 1.25rem;
        border-radius: 8px;
        margin-top: 1.25rem;
    }
    
    .rewrite-title {
        font-size: 0.875rem;
        font-weight: 700;
        color: #065f46;
        margin-bottom: 0.75rem;
    }
    
    .rewrite-text {
        font-size: 0.9375rem;
        color: #047857;
        line-height: 1.6;
    }
    
    .section-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #1e293b;
        margin-bottom: 1.5rem;
    }
    
    .findings-count {
        text-align: right;
        color: #64748b;
        font-size: 0.875rem;
        margin-bottom: 1rem;
    }
    
    /* Button Styling */
    .stButton>button {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 10px;
        font-weight: 700;
        font-size: 0.9375rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px rgba(59, 130, 246, 0.2);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(59, 130, 246, 0.3);
    }
    
    /* File Uploader Styling */
    div[data-testid="stFileUploader"] {
        border: none;
        background: transparent;
    }
    
    div[data-testid="stFileUploader"] > div {
        border: none;
        background: transparent;
    }
</style>
""", unsafe_allow_html=True)

# PRE-UPLOAD HERO SCREEN
if 'contract_id' not in st.session_state:
    st.markdown("""
    <div class="hero-container">
        <div class="pill-badge">Next-Gen Contract Intelligence</div>
        <h1 class="hero-headline">
            Analyze contract risk <span class="hero-gradient">instantly.</span>
        </h1>
        <p class="hero-subtext">
            Upload any contract and get AI-powered risk analysis, clause-by-clause insights, 
            and actionable recommendations in seconds.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="upload-container">', unsafe_allow_html=True)
    st.markdown('<div class="upload-text">Upload Contract Document</div>', unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("Choose a file", type=["docx", "pdf"])
    
    if uploaded_file is not None:
        if st.button("Choose File to Analyze"):
            with st.spinner("Processing contract... This may take a while as models load..."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
                    response = requests.post(f"{API_URL}/upload", files=files)
                    
                    if response.status_code == 200:
                        data = response.json()
                        st.success(f"Contract Processed! ID: {data.get('contract_id')}")
                        st.session_state['contract_id'] = data.get('contract_id')
                        st.rerun()
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Connection Error: {e}")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="trust-indicators">
        <span>🔒 Bank-grade encryption</span>
        <span>•</span>
        <span>✓ SOC2 compliant</span>
    </div>
    """, unsafe_allow_html=True)

# POST-UPLOAD ANALYSIS DASHBOARD
else:
    contract_id = st.session_state['contract_id']
    
    try:
        res = requests.get(f"{API_URL}/{contract_id}")
        if res.status_code == 200:
            contract_data = res.json()
            
            # Header Bar
            col_header1, col_header2 = st.columns([3, 1])
            with col_header1:
                st.markdown("""
                <div class="header-title">
                    🛡️ AI Contract Risk Intelligence
                </div>
                """, unsafe_allow_html=True)
            with col_header2:
                st.markdown('<div style="text-align: right;">', unsafe_allow_html=True)
                st.markdown('<span class="status-badge">✓ Analysis Complete</span>', unsafe_allow_html=True)
                if st.button("Upload Contract"):
                    del st.session_state['contract_id']
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            clauses = contract_data.get('clauses', [])
            
            if clauses:
                # Calculate metrics
                total_clauses = len(clauses)
                high_risk = len([c for c in clauses if c['risk_level'] == 'High'])
                medium_risk = len([c for c in clauses if c['risk_level'] == 'Medium'])
                avg_score = sum(c['risk_score'] for c in clauses) / total_clauses
                
                # Metrics Row
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">📊 Total Clauses</div>
                        <div class="metric-value">{total_clauses}</div>
                        <div class="metric-desc">Analyzed and categorized</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">🚨 High Risk</div>
                        <div class="metric-value" style="color: #dc2626;">{high_risk}</div>
                        <div class="metric-desc">Immediate legal review</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col3:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">⚠️ Medium Risk</div>
                        <div class="metric-value" style="color: #f59e0b;">{medium_risk}</div>
                        <div class="metric-desc">Negotiation points</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col4:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">📈 Risk Score</div>
                        <div class="metric-value" style="color: #dc2626;">{avg_score:.1f}</div>
                        <div class="metric-desc">Average across clauses</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("<br><br>", unsafe_allow_html=True)
                
                # Layout: Sidebar + Main Content
                col_sidebar, col_main = st.columns([1, 3])
                
                with col_sidebar:
                    st.markdown("""
                    <div class="filter-container">
                        <div class="filter-title">🎯 Filters</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    risk_filter = st.selectbox("Risk Level", ["All Risks", "High", "Medium", "Low"])
                    clause_filter = st.selectbox("Clause Type", ["All Categories"] + list(set([c['clause_type'] for c in clauses])))
                    
                    if st.button("Reset Filters"):
                        st.rerun()
                
                with col_main:
                    st.markdown('<div class="section-title">Clause Analysis Feed</div>', unsafe_allow_html=True)
                    
                    # Filter clauses
                    filtered_clauses = clauses
                    if risk_filter != "All Risks":
                        filtered_clauses = [c for c in filtered_clauses if c['risk_level'] == risk_filter]
                    if clause_filter != "All Categories":
                        filtered_clauses = [c for c in filtered_clauses if c['clause_type'] == clause_filter]
                    
                    critical_count = len([c for c in filtered_clauses if c['risk_level'] in ['High', 'Medium']])
                    st.markdown(f'<div class="findings-count">Showing <strong>{critical_count}</strong> critical findings</div>', unsafe_allow_html=True)
                    
                    # Display clause cards
                    for c in filtered_clauses:
                        if c['risk_level'] in ['High', 'Medium']:
                            risk_class = "risk-high" if c['risk_level'] == 'High' else "risk-medium"
                            risk_color = "#dc2626" if c['risk_level'] == 'High' else "#f59e0b"
                            
                            import html
                            clause_text_escaped = html.escape(c['clause_text'])
                            explanation_escaped = html.escape(c.get('explanation', '')) if c.get('explanation') else ''
                            rewrite_escaped = html.escape(c.get('rewrite', '')) if c.get('rewrite') else ''
                            
                            st.markdown(f"""<div class="clause-card">
<div class="clause-header">
<div>
<div class="clause-title">Section {c['clause_index']}: {c['clause_type']}</div>
<div class="clause-subtitle">📊 Semantic analysis identified clause revealing issues</div>
</div>
<div class="risk-score-display">
<div class="risk-score-number" style="color: {risk_color};">{c['risk_score']}/10</div>
<div class="risk-badge {risk_class}">{c['risk_level']} Risk</div>
</div>
</div>
<div class="wording-section">
<div class="wording-label">📄 Original Contract Wording</div>
<div class="wording-box">{clause_text_escaped}</div>
</div>""", unsafe_allow_html=True)
                            
                            if c.get('explanation'):
                                st.markdown(f"""<div class="insight-box">
<div class="insight-title">💡 Intelligence Insight</div>
<div class="insight-text">{explanation_escaped}</div>
</div>""", unsafe_allow_html=True)
                            
                            if c.get('rewrite'):
                                st.markdown(f"""<div class="rewrite-box">
<div class="rewrite-title">✨ Suggested Rewrite</div>
<div class="rewrite-text">{rewrite_escaped}</div>
</div>""", unsafe_allow_html=True)
                            
                            st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.warning("No clauses found.")
        else:
            st.error("Failed to fetch contract details.")
    except Exception as e:
        st.error(f"Error fetching details: {e}")
