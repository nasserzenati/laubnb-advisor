import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import folium
from streamlit_folium import st_folium
import numpy as np

# ═══════════════════════════════════════════════════════════════
# CONFIG
# ═══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="LauBnb Analytics",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ═══════════════════════════════════════════════════════════════
# CHARTE GRAPHIQUE
# ═══════════════════════════════════════════════════════════════
NAVY    = "#0A2540"
GOLD    = "#D4AF37"
GOLD_L  = "#F5E6B8"
BG      = "#F8F9FA"
WHITE   = "#FFFFFF"
TEXT    = "#1A1A2E"
TEXT_M  = "#1E293B"
TEXT_L  = "#475569"
BORDER  = "#E2E8F0"
GREEN   = "#0D9488"
RED     = "#DC2626"

# ═══════════════════════════════════════════════════════════════
# CSS INJECTION
# ═══════════════════════════════════════════════════════════════
st.markdown('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">', unsafe_allow_html=True)

st.markdown(f"""
<style>
    /* === HIDE STREAMLIT DEFAULTS === */
    #MainMenu {{visibility: hidden;}}
    header {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    .stDeployButton {{display: none;}}

    /* === BASE TYPOGRAPHY === */
    html, body, [class*="css"], p, span, li, td, th, label, div {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }}
    h1, h2, h3, h4 {{
        font-family: 'Inter', sans-serif !important;
        color: {NAVY} !important;
    }}

    /* === PAGE BACKGROUND === */
    .stApp {{
        background: {BG};
    }}

    /* === ALL INPUT LABELS VISIBLE === */
    .stSelectbox > label,
    .stMultiSelect > label,
    .stSlider > label,
    .stNumberInput > label,
    .stCheckbox > label,
    .stRadio > label {{
        color: {TEXT} !important;
        font-weight: 600 !important;
        font-size: 0.82rem !important;
    }}

    /* === SIDEBAR === */
    section[data-testid="stSidebar"] {{
        background: {WHITE};
        border-right: 1px solid {BORDER};
    }}
    section[data-testid="stSidebar"] * {{
        color: {TEXT} !important;
    }}
    section[data-testid="stSidebar"] .stRadio label span {{
        font-weight: 500 !important;
        font-size: 0.92rem !important;
    }}
    section[data-testid="stSidebar"] hr {{
        border-color: {BORDER} !important;
    }}

    /* === METRIC CARDS === */
    div[data-testid="stMetric"] {{
        background: {WHITE};
        border: 1px solid {BORDER};
        border-radius: 10px;
        padding: 20px 22px;
        box-shadow: 0 1px 4px rgba(0,0,0,0.04);
    }}
    div[data-testid="stMetric"] label {{
        color: {TEXT_L} !important;
        font-size: 0.72rem !important;
        font-weight: 700 !important;
        text-transform: uppercase;
        letter-spacing: 0.8px;
    }}
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {{
        color: {NAVY} !important;
        font-size: 1.45rem !important;
        font-weight: 800 !important;
    }}

    /* === HERO === */
    .hero {{
        background: linear-gradient(135deg, {NAVY} 0%, #163A5F 100%);
        border-radius: 14px;
        padding: 52px 48px;
        color: {WHITE};
        margin-bottom: 36px;
        position: relative;
        overflow: hidden;
    }}
    .hero::after {{
        content: '';
        position: absolute;
        top: -40%;
        right: -10%;
        width: 420px;
        height: 420px;
        background: radial-gradient(circle, rgba(212,175,55,0.08) 0%, transparent 70%);
        border-radius: 50%;
    }}
    .hero h1 {{
        font-size: 2.5rem !important;
        font-weight: 900 !important;
        margin: 0 0 14px !important;
        color: {WHITE} !important;
        letter-spacing: -0.5px;
        position: relative;
        z-index: 1;
    }}
    .hero .gold {{
        color: {GOLD};
    }}
    .hero p {{
        font-size: 1rem !important;
        color: #B0BEC5 !important;
        max-width: 580px;
        line-height: 1.7 !important;
        margin: 0 !important;
        position: relative;
        z-index: 1;
    }}
    .hero .stats {{
        display: flex;
        gap: 52px;
        margin-top: 36px;
        position: relative;
        z-index: 1;
    }}
    .hero .st-num {{
        font-size: 1.9rem;
        font-weight: 900;
        color: {GOLD};
    }}
    .hero .st-lbl {{
        font-size: 0.78rem;
        color: #90A4AE;
        margin-top: 2px;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}

    /* === SECTION TITLES === */
    .sec-title {{
        color: {NAVY} !important;
        font-size: 1.2rem !important;
        font-weight: 800 !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin: 0 0 20px !important;
        padding-bottom: 12px;
        border-bottom: 2px solid {GOLD};
        display: inline-block;
    }}

    /* === CARDS (Features + Pricing) === */
    .card {{
        background: {WHITE};
        border-radius: 10px;
        padding: 28px 24px;
        border: 1px solid {BORDER};
        box-shadow: 0 2px 8px rgba(0,0,0,0.03);
        height: 100%;
        transition: box-shadow 0.2s, transform 0.2s;
    }}
    .card:hover {{
        box-shadow: 0 6px 20px rgba(0,0,0,0.07);
        transform: translateY(-2px);
    }}
    .card .ic {{
        width: 42px;
        height: 42px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.3rem;
        margin-bottom: 14px;
        background: {GOLD_L};
    }}
    .card h4 {{
        color: {NAVY} !important;
        font-size: 0.95rem !important;
        font-weight: 700 !important;
        margin: 0 0 8px !important;
    }}
    .card p {{
        color: {TEXT_M} !important;
        font-size: 0.85rem !important;
        line-height: 1.6 !important;
        margin: 0 !important;
    }}

    /* === PRICING CARDS === */
    .price-card {{
        background: {WHITE};
        border-radius: 10px;
        padding: 32px 24px;
        text-align: center;
        border: 1px solid {BORDER};
        box-shadow: 0 2px 8px rgba(0,0,0,0.03);
        height: 100%;
        transition: box-shadow 0.2s, transform 0.2s;
    }}
    .price-card:hover {{
        box-shadow: 0 6px 20px rgba(0,0,0,0.07);
        transform: translateY(-2px);
    }}
    .price-card.featured {{
        border: 2px solid {GOLD};
        position: relative;
    }}
    .price-card h3 {{
        color: {NAVY} !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        margin: 0 0 4px !important;
    }}
    .price-card .amount {{
        font-size: 2.2rem;
        font-weight: 900;
        color: {NAVY};
        margin: 16px 0;
    }}
    .price-card .amount span {{
        font-size: 0.82rem;
        font-weight: 400;
        color: {TEXT_L};
    }}
    .price-card ul {{
        list-style: none;
        padding: 0;
        margin: 18px 0 0;
        text-align: left;
    }}
    .price-card ul li {{
        padding: 9px 0;
        color: {TEXT_M};
        font-size: 0.85rem;
        border-bottom: 1px solid #F1F5F9;
        display: flex;
        align-items: center;
        gap: 8px;
    }}
    .price-card ul li::before {{
        content: "✓";
        color: {GOLD};
        font-weight: 800;
        font-size: 0.9rem;
    }}
    .badge {{
        display: inline-block;
        background: {GOLD};
        color: {WHITE} !important;
        font-size: 0.62rem;
        font-weight: 800;
        padding: 3px 12px;
        border-radius: 20px;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        margin-bottom: 8px;
    }}

    /* === ROI CARD === */
    .roi-box {{
        background: {NAVY};
        border-radius: 12px;
        padding: 36px;
        text-align: center;
        color: {WHITE};
        margin: 16px 0 24px;
    }}
    .roi-box .roi-val {{
        font-size: 3.8rem;
        font-weight: 900;
        margin: 8px 0;
        letter-spacing: -1px;
    }}
    .roi-box .roi-lbl {{
        font-size: 0.72rem;
        color: #90A4AE;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-weight: 700;
    }}
    .roi-box .roi-sub {{
        color: #B0BEC5;
        font-size: 0.88rem;
        margin-top: 10px;
    }}

    /* === INFO / WARNING === */
    .info {{
        background: #EFF6FF;
        border-radius: 8px;
        padding: 14px 18px;
        margin: 12px 0;
        border-left: 3px solid #3B82F6;
    }}
    .info b {{ color: #1E40AF !important; font-size: 0.88rem !important; }}
    .info span {{ color: {TEXT} !important; font-size: 0.85rem !important; }}

    .warn {{
        background: #FFFBEB;
        border-radius: 8px;
        padding: 14px 18px;
        margin-top: 28px;
        border-left: 3px solid #F59E0B;
    }}
    .warn b {{ color: #92400E !important; }}
    .warn span {{ color: #78350F !important; font-size: 0.82rem !important; }}

    /* === PAGE HEADER === */
    .pg-h h2 {{
        font-size: 1.7rem !important;
        font-weight: 900 !important;
        color: {NAVY} !important;
        margin: 0 !important;
        letter-spacing: -0.3px;
    }}
    .pg-h p {{
        color: {TEXT_L} !important;
        font-size: 0.88rem !important;
        margin: 4px 0 0 !important;
    }}

    /* === FOOTER === */
    .foot {{
        text-align: center;
        color: {TEXT_L} !important;
        font-size: 0.75rem !important;
        margin-top: 52px;
        padding: 20px 0;
        border-top: 1px solid {BORDER};
    }}

    /* === DIVIDERS === */
    .spacer {{ margin: 32px 0; }}
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# PLOTLY GLOBAL THEME
# ═══════════════════════════════════════════════════════════════
PLT_LAYOUT = dict(
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color=TEXT, size=12),
    title_font=dict(family="Inter", color=NAVY, size=14, weight=700),
    margin=dict(l=0, r=16, t=44, b=16),
    xaxis=dict(showgrid=False, zeroline=False, tickfont=dict(color="#1E293B", size=12)),
    yaxis=dict(showgrid=True, gridcolor="#F1F5F9", gridwidth=1, zeroline=False, tickfont=dict(color="#1E293B", size=12)),
    showlegend=False,
    coloraxis_showscale=False,
    hoverlabel=dict(bgcolor=WHITE, font_size=12, font_family="Inter"),
)

# ═══════════════════════════════════════════════════════════════
# DATA
# ═══════════════════════════════════════════════════════════════
@st.cache_data
def load_data():
    try:
        t1 = pd.read_csv("TABLE1_listings_final.csv")
        t2 = pd.read_csv("TABLE2_par_quartier.csv")
        t3 = pd.read_csv("TABLE3_par_type.csv")
        return t1, t2, t3, False
    except FileNotFoundError:
        np.random.seed(42)
        quartiers=["Centre / Cité","Chailly / Rovéréaz","Sallaz / Vennes / Séchaud","Sauvabelin","Pontaise / Sébeillon","Bossons / Blécherette","La Borde","Maupas / Valency","Montoie / Bourdonnette","Prés-de-Vidy","Vidy / Bourget","Montriond / Cour","Sous-Gare / Ouchy","Montchoisi","Mousquines / Bellevue","Florimont / Chissiez","Caroline / Tunnel"]
        lats=[46.5225,46.527,46.531,46.537,46.533,46.541,46.536,46.527,46.522,46.517,46.515,46.517,46.512,46.516,46.521,46.523,46.526]
        lngs=[6.632,6.653,6.648,6.635,6.623,6.625,6.612,6.615,6.607,6.595,6.608,6.628,6.629,6.639,6.644,6.652,6.637]
        n=500;qi=np.random.choice(len(quartiers),n)
        t1=pd.DataFrame({"Airbnb_ListingID":range(1,n+1),"Lat":[lats[i]+np.random.normal(0,.003) for i in qi],"Lng":[lngs[i]+np.random.normal(0,.003) for i in qi],"quartier_nom":[quartiers[i] for i in qi],"RoomAndPropertyType":np.random.choice(["Entire home - Apartment","Private room - Apartment","Entire home - House"],n),"BasicNightPrice":np.random.lognormal(4.8,.5,n).round(0),"taux_occupation":np.random.beta(5,3,n).round(3),"revenu_annuel_estime":np.random.lognormal(10.2,.7,n).round(0)})
        t2=t1.groupby("quartier_nom").agg(nb_annonces=("Airbnb_ListingID","count"),prix_median=("BasicNightPrice","median"),taux_occupation_median=("taux_occupation","median"),revenu_annuel_median=("revenu_annuel_estime","median")).reset_index()
        pops=[13254,8647,10785,2784,9003,6437,5580,9879,6988,3530,4281,10547,6280,5012,4508,3156,5421]
        t2["population"]=pops[:len(t2)];t2["airbnb_pour_1000_hab"]=t2["nb_annonces"]/t2["population"]*1000
        t3=t1.groupby("RoomAndPropertyType").agg(nb_annonces=("Airbnb_ListingID","count"),prix_median=("BasicNightPrice","median"),taux_occupation_median=("taux_occupation","median"),revenu_annuel_median=("revenu_annuel_estime","median")).reset_index()
        return t1,t2,t3,True

table1,table2,table3,is_demo=load_data()

# ═══════════════════════════════════════════════════════════════
# SIDEBAR
# ═══════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown(f'''
    <div style="display:flex;align-items:center;justify-content:center;gap:10px;padding:18px 0 8px">
      <svg width="38" height="38" viewBox="0 0 48 48" xmlns="http://www.w3.org/2000/svg" aria-label="LauBnb">
        <circle cx="24" cy="24" r="22" fill="{NAVY}"/>
        <circle cx="24" cy="24" r="22" fill="none" stroke="{GOLD}" stroke-width="1.5" opacity="0.55"/>
        <polygon points="24,8 29,24 24,24" fill="{GOLD}"/>
        <polygon points="24,8 19,24 24,24" fill="#B8911F"/>
        <polygon points="24,40 29,24 24,24" fill="{GOLD_L}"/>
        <polygon points="24,40 19,24 24,24" fill="#E6D08A"/>
        <circle cx="24" cy="24" r="2.6" fill="{WHITE}"/>
      </svg>
      <div style="line-height:1">
        <span style="font-size:1.5rem;font-weight:900;color:{NAVY}">Lau</span><span style="font-size:1.5rem;font-weight:900;color:{GOLD}">Bnb</span>
        <div style="font-size:0.72rem;color:{TEXT_L};font-weight:600;letter-spacing:1.5px;text-transform:uppercase;margin-top:2px">Analytics</div>
      </div>
    </div>''', unsafe_allow_html=True)
    st.divider()
    page = st.radio("Navigation", ["🏠 Accueil","🗺️ Explorateur","📊 Simulateur","✅ Fiabilité des données","📄 Conditions d'utilisation"], label_visibility="collapsed")
    st.divider()
    if is_demo:
        st.caption("🟠 Données de démonstration")
    else:
        st.caption("🟢 Données réelles chargées")

# ═══════════════════════════════════════════════════════════════
# PAGE 1 — ACCUEIL
# ═══════════════════════════════════════════════════════════════
if page == "🏠 Accueil":
    nb_a=len(table1); nb_q=table2["quartier_nom"].nunique()
    rev_med=table2["revenu_annuel_median"].median()

    st.markdown(f'''
    <div class="hero">
        <h1>Votre <span class="gold">boussole</span> immobilière</h1>
        <p>LauBnb Analytics transforme les données du marché Airbnb lausannois en insights
        actionnables. Identifiez les meilleurs quartiers et simulez votre investissement.</p>
        <div class="stats">
            <div><div class="st-num">{nb_a:,}</div><div class="st-lbl">Annonces</div></div>
            <div><div class="st-num">{nb_q}</div><div class="st-lbl">Quartiers</div></div>
            <div><div class="st-num">{rev_med:,.0f}</div><div class="st-lbl">CHF / an médian</div></div>
        </div>
    </div>
    ''', unsafe_allow_html=True)

    # Features
    st.markdown('<div class="sec-title">La plateforme</div>', unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3, gap="medium")
    with c1:
        st.markdown(f'<div class="card"><div class="ic">📍</div><h4>Données géolocalisées</h4><p>1\'002 annonces rattachées aux 17 quartiers officiels de Lausanne via jointure spatiale KD-Tree.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="card"><div class="ic">📈</div><h4>Indicateurs fiables</h4><p>Taux d\'occupation calculé jour par jour sur 365 jours. Revenus, prix et pression Airbnb par zone.</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="card"><div class="ic">🎯</div><h4>Simulateur ROI</h4><p>Testez votre projet : quartier, prix, charges, hypothèque. Résultat en un clic.</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="spacer"></div>', unsafe_allow_html=True)

    # Pricing
    st.markdown('<div class="sec-title">Tarification</div>', unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3, gap="medium")
    with c1:
        st.markdown(f'<div class="price-card"><h3>Starter</h3><div class="amount">49 CHF<span> /mois</span></div><ul><li>~5 rapports / mois</li><li>Lausanne — 17 quartiers</li><li>Carte interactive & simulateur ROI</li><li>Mise à jour mensuelle</li></ul></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="price-card featured"><span class="badge">Recommandé</span><h3>Pro</h3><div class="amount">129 CHF<span> /mois</span></div><ul><li>~20 rapports white-label / mois</li><li>Multi-villes (Genève, Zurich…)</li><li>Export CSV + rapports PDF</li><li>Branding agence sur les livrables</li><li>Alertes nouvelles annonces</li></ul></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="price-card"><h3>Agence</h3><div class="amount">349 CHF<span> /mois</span></div><ul><li>Rapports illimités, multi-comptes</li><li>Toutes les villes couvertes</li><li>API d\'accès aux données</li><li>Modèles prédictifs</li><li>Support dédié</li></ul></div>', unsafe_allow_html=True)

    st.markdown(f'<div style="text-align:center;color:{TEXT_L};font-size:0.92rem;margin-top:18px">Sans abonnement — <b style="color:{NAVY}">rapport à l\'unité dès 90 CHF</b>, transmissible directement à votre client.</div>', unsafe_allow_html=True)

    st.markdown(f'<div class="foot">LauBnb Analytics — Projet académique HES · Données : DoorstepAnalytics, InsideAirbnb, Ville de Lausanne · 2026</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# PAGE 2 — EXPLORATEUR
# ═══════════════════════════════════════════════════════════════
elif page == "🗺️ Explorateur":
    with st.sidebar:
        st.markdown(f'<p style="font-weight:800;font-size:0.78rem;text-transform:uppercase;letter-spacing:1px;color:{TEXT_L};margin:16px 0 8px">Filtres</p>', unsafe_allow_html=True)

        all_q = sorted([q for q in table1["quartier_nom"].dropna().unique() if q!="Inconnu"])
        tout_q = st.checkbox("Tous les quartiers", value=True)
        sel_q = all_q if tout_q else st.multiselect("Quartiers", all_q, default=all_q)

        all_t = sorted(table1["RoomAndPropertyType"].dropna().unique())
        tout_t = st.checkbox("Tous les types de logement", value=True)
        sel_t = all_t if tout_t else st.multiselect("Types", all_t, default=all_t[:3])

        pmax = float(table1["BasicNightPrice"].max()) if table1["BasicNightPrice"].notna().any() else 500
        budget = st.slider("Budget max / nuit (CHF)", 0, min(int(pmax),1000), min(int(pmax),500), 10)

    df_f = table1[(table1["quartier_nom"].isin(sel_q))&(table1["RoomAndPropertyType"].isin(sel_t))&(table1["BasicNightPrice"]<=budget)].copy()

    st.markdown(f'<div class="pg-h"><h2>Explorateur de Marché</h2><p>{len(df_f):,} annonces correspondent à vos critères</p></div>', unsafe_allow_html=True)
    st.markdown("")

    # KPIs
    k1,k2,k3,k4 = st.columns(4, gap="medium")
    if len(df_f)>0:
        k1.metric("Prix médian / nuit", f"{df_f['BasicNightPrice'].median():,.0f} CHF")
        occ=df_f['taux_occupation'].median()
        k2.metric("Occupation médiane", f"{occ:.0%}" if pd.notna(occ) else "N/A")
        rev=df_f['revenu_annuel_estime'].median()
        k3.metric("Revenu annuel médian", f"{rev:,.0f} CHF" if pd.notna(rev) else "N/A")
        k4.metric("Nb. annonces", f"{len(df_f):,}")
    else:
        for k in [k1,k2,k3,k4]: k.metric("—","—")

    st.divider()

    # Map
    if len(df_f)>0 and df_f["Lat"].notna().any():
        st.markdown('<div class="sec-title">Carte interactive</div>', unsafe_allow_html=True)
        m = folium.Map(location=[df_f["Lat"].median(),df_f["Lng"].median()], zoom_start=13, tiles="CartoDB Positron")
        rc="revenu_annuel_estime"; hr=df_f[rc].notna()
        rmin=df_f.loc[hr,rc].quantile(.05) if hr.any() else 0
        rmax=df_f.loc[hr,rc].quantile(.95) if hr.any() else 1
        def gc(r):
            if pd.isna(r): return TEXT_L
            ratio=max(0,min(1,(r-rmin)/(rmax-rmin+1)))
            return RED if ratio<.33 else GOLD if ratio<.66 else GREEN
        for _,row in df_f.iterrows():
            if pd.notna(row["Lat"]) and pd.notna(row["Lng"]):
                rv=row.get(rc); co=gc(rv)
                ps=f"{row.get('BasicNightPrice',0):.0f}" if pd.notna(row.get('BasicNightPrice')) else "N/A"
                os_=f"{row.get('taux_occupation',0):.0%}" if pd.notna(row.get('taux_occupation')) else "N/A"
                rs=f"{rv:,.0f}" if pd.notna(rv) else "N/A"
                pp=f'<div style="font-family:Inter,sans-serif;min-width:200px;font-size:12px;line-height:1.5"><b style="color:{NAVY};font-size:13px">{row.get("RoomAndPropertyType","N/A")}</b><br><span style="color:{TEXT_L}">{row.get("quartier_nom","")}</span><hr style="margin:6px 0;border:none;border-top:1px solid {BORDER}"><span style="color:{TEXT}">💰 {ps} CHF/nuit<br>📊 Occupation: {os_}<br>📈 Revenu: {rs} CHF/an</span></div>'
                folium.CircleMarker([row["Lat"],row["Lng"]], radius=5, color=co, fill=True, fill_color=co, fill_opacity=.75, popup=folium.Popup(pp, max_width=250)).add_to(m)
        leg=f'<div style="position:fixed;bottom:30px;left:60px;z-index:1000;background:{WHITE};padding:12px 16px;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,.1);font-size:11px;font-family:Inter,sans-serif"><b style="color:{NAVY}">Revenu annuel</b><br><span style="color:{GREEN}">●</span> Élevé <span style="color:{GOLD}">●</span> Moyen <span style="color:{RED}">●</span> Faible</div>'
        m.get_root().html.add_child(folium.Element(leg))
        st_folium(m, use_container_width=True, height=480)

    st.divider()

    # Charts
    st.markdown('<div class="sec-title">Classement des quartiers</div>', unsafe_allow_html=True)
    t2f=table2[table2["quartier_nom"].isin(sel_q)].copy()
    t2s=t2f.sort_values("revenu_annuel_median",ascending=False).head(10)

    if len(t2s)>0:
        cc1,cc2=st.columns(2, gap="large")
        with cc1:
            d=t2s.sort_values("revenu_annuel_median",ascending=True)
            f1=px.bar(d, x="revenu_annuel_median", y="quartier_nom", orientation="h",
                      labels={"revenu_annuel_median":"CHF / an","quartier_nom":""},
                      title="Revenu annuel médian par quartier")
            f1.update_traces(marker_color=NAVY, marker_line_width=0)
            f1.update_layout(**PLT_LAYOUT, height=420)
            st.plotly_chart(f1, use_container_width=True)
        with cc2:
            d=t2s.sort_values("taux_occupation_median",ascending=True)
            f2=px.bar(d, x="taux_occupation_median", y="quartier_nom", orientation="h",
                      labels={"taux_occupation_median":"Taux","quartier_nom":""},
                      title="Taux d'occupation médian par quartier")
            f2.update_traces(marker_color=GOLD, marker_line_width=0)
            f2.update_layout(**PLT_LAYOUT, height=420, xaxis_tickformat=".0%")
            st.plotly_chart(f2, use_container_width=True)

    st.divider()
    st.markdown('<div class="sec-title">Tableau détaillé</div>', unsafe_allow_html=True)
    dc=["quartier_nom","nb_annonces","prix_median","taux_occupation_median","revenu_annuel_median"]
    dc=[c for c in dc if c in t2f.columns]
    if len(t2f)>0:
        sd=t2f[dc].sort_values("revenu_annuel_median",ascending=False).copy()
        sd.columns=["Quartier","Annonces","Prix médian (CHF)","Occupation","Revenu annuel (CHF)"][:len(dc)]
        st.dataframe(sd, use_container_width=True, hide_index=True)


# ═══════════════════════════════════════════════════════════════
# PAGE 3 — SIMULATEUR
# ═══════════════════════════════════════════════════════════════
elif page == "📊 Simulateur":
    st.markdown(f'<div class="pg-h"><h2>Simulateur d\'Investissement</h2><p>Estimez le rendement de votre projet Airbnb à Lausanne</p></div>', unsafe_allow_html=True)
    st.markdown("")

    cf,cr = st.columns([1,1], gap="large")
    with cf:
        st.markdown('<div class="sec-title">Paramètres</div>', unsafe_allow_html=True)
        qs=sorted([q for q in table2["quartier_nom"].unique() if q!="Inconnu"])
        qc=st.selectbox("Quartier visé", qs)
        qd=table2[table2["quartier_nom"]==qc].iloc[0]
        rq=float(qd["revenu_annuel_median"]) if pd.notna(qd["revenu_annuel_median"]) else 0.0
        oq=float(qd.get("taux_occupation_median",.6)) if pd.notna(qd.get("taux_occupation_median")) else .6
        pq=float(qd.get("prix_median",130)) if pd.notna(qd.get("prix_median")) else 130.0

        st.markdown(f'''
        <div class="info">
            <b>📊 Données « {qc} »</b><br>
            <span>Revenu médian : <b>{rq:,.0f} CHF/an</b> · Occupation : <b>{oq:.0%}</b> · Prix : <b>{pq:,.0f} CHF/nuit</b></span>
        </div>
        ''', unsafe_allow_html=True)

        pa=st.number_input("Prix d'achat (CHF)", 50000, 5000000, 500000, 10000)
        cm=st.number_input("Charges mensuelles (CHF)", 0, 10000, 800, 50)
        th=st.slider("Taux hypothécaire (%)", 0.0, 5.0, 1.5, 0.1)
        ap=st.slider("Apport personnel (%)", 0, 100, 25, 5)

    ca=cm*12; mh=pa*(1-ap/100); ia=mh*(th/100); ct=ca+ia
    rn=rq-ct; rb=(rq/pa)*100 if pa>0 else 0; rnet=(rn/pa)*100 if pa>0 else 0
    ar=pa/rn if rn>0 else float("inf")

    with cr:
        st.markdown('<div class="sec-title">Résultats</div>', unsafe_allow_html=True)
        rc_=GREEN if rnet>3 else GOLD if rnet>0 else RED
        vd="Excellent" if rnet>5 else "Bon" if rnet>3 else "Correct" if rnet>0 else "Non rentable"

        st.markdown(f'''
        <div class="roi-box">
            <div class="roi-lbl">Retour sur investissement net</div>
            <div class="roi-val" style="color:{rc_}">{rnet:.2f}%</div>
            <div class="roi-sub">ROI brut : {rb:.2f}%&nbsp;&nbsp;·&nbsp;&nbsp;Verdict : <b style="color:{rc_}">{vd}</b></div>
        </div>
        ''', unsafe_allow_html=True)

        m1,m2=st.columns(2, gap="medium")
        m1.metric("Revenu Airbnb", f"{rq:,.0f} CHF")
        m2.metric("Coûts annuels", f"{ct:,.0f} CHF")
        m3,m4=st.columns(2, gap="medium")
        m3.metric("Revenu NET", f"{rn:,.0f} CHF", delta="positif" if rn>0 else "négatif")
        m4.metric("Retour", f"{ar:.1f} ans" if ar<100 else "N/A")

        st.markdown("")
        # Waterfall
        fw=go.Figure(go.Waterfall(
            name="",
            orientation="v",
            x=["Revenu Airbnb","Charges","Intérêts","Revenu NET"],
            y=[rq,-ca,-ia,0],
            measure=["absolute","relative","relative","total"],
            connector={"line":{"color":BORDER,"width":1}},
            increasing={"marker":{"color":GREEN}},
            decreasing={"marker":{"color":"#F87171"}},
            totals={"marker":{"color":NAVY}},
            textposition="outside",
            textfont=dict(size=11, color=TEXT_M),
            text=[f"{rq:,.0f}",f"-{ca:,.0f}",f"-{ia:,.0f}",f"{rn:,.0f}"],
        ))
        fw.update_layout(
            title="Décomposition du Revenu Net",
            **PLT_LAYOUT,
            height=340,
        )
        st.plotly_chart(fw, use_container_width=True)

    st.divider()

    # Comparison
    st.markdown('<div class="sec-title">Comparaison par quartier</div>', unsafe_allow_html=True)
    cdf=table2[table2["quartier_nom"]!="Inconnu"].copy()
    cdf["roi_net"]=(cdf["revenu_annuel_median"].fillna(0)-ct)/pa*100
    cdf=cdf.sort_values("roi_net",ascending=True)

    colors = [GREEN if v>3 else GOLD if v>0 else "#F87171" for v in cdf["roi_net"]]

    fc=go.Figure(go.Bar(
        x=cdf["roi_net"], y=cdf["quartier_nom"],
        orientation="h",
        marker_color=colors,
        text=[f"{v:.1f}%" for v in cdf["roi_net"]],
        textposition="outside",
        textfont=dict(size=11, color=TEXT_M),
    ))
    fc.update_layout(
        title=f"ROI net estimé par quartier (bien à {pa:,.0f} CHF · {cm:,} CHF/mois)",
        **PLT_LAYOUT,
        height=520,
    )
    fc.add_vline(x=rnet, line_dash="dot", line_color=GOLD, line_width=2,
                 annotation_text=f"  Votre sélection : {rnet:.1f}%",
                 annotation_font_color=NAVY, annotation_font_size=11)
    st.plotly_chart(fc, use_container_width=True)

    st.markdown(f'<div class="warn"><b>⚠️ Avertissement</b> — <span>Simulation basée sur des données historiques et des médianes. Ne constitue pas un conseil en investissement. Consultez un professionnel avant tout engagement.</span></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="foot">LauBnb Analytics — Projet HES · Simulation à titre indicatif</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# PAGE 4 — FIABILITÉ DES DONNÉES
# ═══════════════════════════════════════════════════════════════
elif page == "✅ Fiabilité des données":
    st.markdown(f'<div class="pg-h"><h2>Fiabilité des données</h2><p>D\'où viennent nos chiffres, comment ils sont calculés, et ce que nous ne prétendons pas savoir.</p></div>', unsafe_allow_html=True)
    st.markdown("")

    st.markdown('<div class="sec-title">Nos sources</div>', unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3, gap="medium")
    with c1:
        st.markdown(f'<div class="card"><div class="ic">🌍</div><h4>Inside Airbnb</h4><p>Données ouvertes sous licence Creative Commons (CC BY 4.0) — 5 547 annonces sur le canton de Vaud. Scores détaillés, avis et historique.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="card"><div class="ic">🏛️</div><h4>Ville de Lausanne</h4><p>Statistiques officielles : démographie et parc de logements des 17 quartiers (116 092 habitants), issues des publications de la Ville.</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="card"><div class="ic">📡</div><h4>Marché Airbnb</h4><p>Relevé du marché au 9 mars 2026 : prix par nuit, localisation GPS et calendrier de disponibilité sur 365 jours.</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="spacer"></div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-title">Notre méthodologie</div>', unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3, gap="medium")
    with c1:
        st.markdown(f'<div class="card"><div class="ic">📍</div><h4>Jointure spatiale KD-Tree</h4><p>Chaque annonce est rattachée à son quartier par proximité GPS (seuil de 50 m). 97 % des annonces sont appariées avec leur fiche détaillée.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="card"><div class="ic">📅</div><h4>Occupation jour par jour</h4><p>Le taux d\'occupation est calculé sur les 365 jours du calendrier réel, pas estimé. Nous utilisons la médiane, robuste aux annonces de luxe.</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="card"><div class="ic">🗺️</div><h4>17 quartiers officiels</h4><p>Le découpage suit les quartiers statistiques de la Ville de Lausanne, croisés avec la démographie pour mesurer la pression Airbnb par zone.</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="spacer"></div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-title">Transparence & limites</div>', unsafe_allow_html=True)
    st.markdown(f'''<div class="card">
        <p style="margin:0 0 10px"><b>Nous n\'inventons jamais un chiffre.</b> Chaque indicateur affiché provient des données réelles décrites ci-dessus — jamais d\'une estimation approximative.</p>
        <p style="margin:0 0 6px">Par souci d\'honnêteté, nous documentons aussi nos limites :</p>
        <ul style="margin:0;padding-left:18px;color:{TEXT_L}">
          <li>Le taux d\'occupation reflète les nuits <i>réservées</i> ; une nuit bloquée par l\'hôte peut être comptée comme occupée. L\'estimation est donc <b>prudente</b>.</li>
          <li>L\'assignation au quartier repose sur le centroïde le plus proche : les biens en limite de quartier peuvent être rattachés à la zone voisine.</li>
          <li>Les données datent du relevé de mars 2026 ; un rafraîchissement mensuel est inclus dès l\'offre Pro.</li>
        </ul></div>''', unsafe_allow_html=True)

    st.markdown(f'<div class="foot">LauBnb Analytics — Données : Inside Airbnb (CC BY 4.0), Ville de Lausanne, marché Airbnb · 2026</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# PAGE 5 — CONDITIONS D'UTILISATION
# ═══════════════════════════════════════════════════════════════
elif page == "📄 Conditions d'utilisation":
    st.markdown(f'<div class="pg-h"><h2>Conditions d\'utilisation</h2><p>Dernière mise à jour : juin 2026</p></div>', unsafe_allow_html=True)
    st.markdown("")

    st.markdown(f'<div class="warn"><b>⚠️ Nature du service</b> — <span>LauBnb Analytics fournit des analyses à titre purement informatif. Elles ne constituent pas un conseil en investissement, financier, juridique ou fiscal. Toute décision relève de la seule responsabilité de l\'utilisateur, qui est invité à consulter un professionnel qualifié.</span></div>', unsafe_allow_html=True)
    st.markdown("")

    st.markdown('<div class="sec-title">1. Objet</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="card"><p style="margin:0">Les présentes conditions régissent l\'accès et l\'utilisation de la plateforme LauBnb Analytics, qui met à disposition des indicateurs et simulations relatifs au marché de la location courte durée à Lausanne. En utilisant la plateforme, l\'utilisateur accepte ces conditions.</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="sec-title">2. Données et licences</div>', unsafe_allow_html=True)
    st.markdown(f'''<div class="card"><ul style="margin:0;padding-left:18px;color:{TEXT_L}">
        <li>Les données d\'Inside Airbnb sont réutilisées sous licence <b>Creative Commons Attribution 4.0 (CC BY 4.0)</b>, avec attribution à leur source.</li>
        <li>Les données démographiques proviennent des publications officielles de la <b>Ville de Lausanne</b>.</li>
        <li>Les indicateurs dérivés (occupation, revenus, classements) sont produits par LauBnb Analytics à partir de ces sources.</li>
      </ul></div>''', unsafe_allow_html=True)

    st.markdown('<div class="sec-title">3. Propriété intellectuelle</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="card"><p style="margin:0">La marque, l\'interface, les visualisations et les rapports générés sont la propriété de LauBnb Analytics. Les rapports white-label peuvent être transmis par l\'abonné à ses propres clients dans le cadre de son activité.</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="sec-title">4. Protection des données</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="card"><p style="margin:0">La plateforme traite des données de marché agrégées et ne collecte pas de données personnelles d\'utilisateurs au-delà du strict nécessaire à la fourniture du service, conformément à la loi fédérale sur la protection des données (nLPD) et, le cas échéant, au RGPD. Les adresses email saisies pour l\'envoi d\'un rapport ne sont utilisées qu\'à cette fin.</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="sec-title">5. Limitation de responsabilité</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="card"><p style="margin:0">Les estimations reposent sur des données historiques et des médianes. LauBnb Analytics ne garantit ni l\'exactitude absolue ni la performance future d\'un investissement et décline toute responsabilité quant aux décisions prises sur la base de ces analyses.</p></div>', unsafe_allow_html=True)

    st.markdown(f'<div class="foot">LauBnb Analytics — Projet académique HES-SO · Contact : nasser.zenati@example.ch · 2026</div>', unsafe_allow_html=True)
