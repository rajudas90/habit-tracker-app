import streamlit as st


def render_home_page():
    st.markdown("""
    <style>
        html {
            scroll-behavior: smooth !important;
        }
        /* Hide default Streamlit toolbar, footer, and auto-link chain icons */
        header[data-testid="stHeader"] {
            background: transparent;
            height: 0px;
        }
        footer {
            visibility: hidden;
        }
        [data-testid="stHeaderActionElements"] {
            display: none !important;
        }
        .block-container {
            padding-top: 0rem !important;
            padding-bottom: 2rem !important;
            padding-left: 0rem !important;
            padding-right: 0rem !important;
            max-width: 100% !important;
        }
        /* Override Streamlit primary button color to Emerald Green (#059669) */
        div.stButton > button[kind="primary"] {
            background-color: #059669 !important;
            border-color: #059669 !important;
            color: #FFFFFF !important;
            font-weight: 600 !important;
            border-radius: 8px !important;
            padding: 0.45rem 1.25rem !important;
            box-shadow: 0 2px 6px rgba(5, 150, 105, 0.2) !important;
        }
        div.stButton > button[kind="primary"]:hover {
            background-color: #047857 !important;
            border-color: #047857 !important;
            box-shadow: 0 4px 12px rgba(5, 150, 105, 0.3) !important;
        }
        div.stButton > button[kind="secondary"] {
            background-color: #FFFFFF !important;
            border: 1px solid #D1D5DB !important;
            color: #111827 !important;
            font-weight: 600 !important;
            border-radius: 8px !important;
            padding: 0.45rem 1.25rem !important;
        }
        /* Top Nav */
        .hf-brand {
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 1.2rem;
            font-weight: 700;
            color: #111827;
            text-decoration: none !important;
        }
        .hf-logo-box {
            width: 28px;
            height: 28px;
            background: #ECFDF5;
            color: #059669;
            border-radius: 6px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 15px;
            font-weight: 800;
        }
        .hf-badge-tag {
            font-size: 0.72rem;
            font-weight: 500;
            background: #F3F4F6;
            color: #4B5563;
            padding: 3px 8px;
            border-radius: 999px;
        }
        .hf-nav-links {
            display: flex;
            gap: 28px;
            align-items: center;
            justify-content: center;
        }
        .hf-nav-links a {
            color: #374151 !important;
            text-decoration: none !important;
            font-size: 0.92rem;
            font-weight: 500;
            transition: color 0.15s ease;
        }
        .hf-nav-links a:hover {
            color: #059669 !important;
        }
        /* Cream Hero Background */
        .hf-hero-wrap {
            background: linear-gradient(180deg, #FAF9F5 0%, #FAF9F5 82%, #FFFFFF 100%);
            padding: 44px 5% 30px 5%;
            text-align: center;
        }
        .hf-pill {
            display: inline-block;
            background: #FFFFFF;
            border: 1px solid #E5E7EB;
            color: #374151;
            font-size: 0.82rem;
            font-weight: 500;
            padding: 6px 14px;
            border-radius: 999px;
            margin-bottom: 18px;
            box-shadow: 0 1px 2px rgba(0,0,0,0.04);
        }
        .hf-h1 {
            font-size: 3.1rem;
            font-weight: 800;
            color: #111827;
            letter-spacing: -0.02em;
            margin: 0 0 14px 0;
            line-height: 1.15;
        }
        .hf-sub {
            font-size: 1.1rem;
            color: #4B5563;
            max-width: 650px;
            margin: 0 auto 24px auto;
            line-height: 1.55;
        }
        .hf-meta {
            font-size: 0.82rem;
            color: #6B7280;
            margin-top: 12px;
        }
        /* Mockup Dashboard Preview Card (Matches Screenshot 1) */
        .hf-preview-card {
            max-width: 880px;
            margin: 28px auto 0 auto;
            background: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 14px;
            box-shadow: 0 12px 32px rgba(0,0,0,0.06);
            overflow: hidden;
            text-align: left;
        }
        .hf-window-bar {
            background: #FFFFFF;
            padding: 10px 16px;
            border-bottom: 1px solid #F1F5F9;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }
        .hf-window-dots {
            display: flex;
            gap: 6px;
        }
        .hf-dot {
            width: 10px;
            height: 10px;
            border-radius: 50%;
            display: inline-block;
        }
        .hf-url-pill {
            flex: 1;
            max-width: 340px;
            height: 12px;
            background: #F1F5F9;
            border-radius: 6px;
            margin: 0 auto;
        }
        .hf-preview-inner {
            padding: 20px 24px 24px 24px;
            background: #F8FAFC;
        }
        .hf-preview-title {
            font-weight: 700;
            font-size: 0.98rem;
            color: #1E293B;
            margin-bottom: 14px;
        }
        .hf-preview-body {
            display: flex;
            gap: 16px;
            align-items: stretch;
            flex-wrap: wrap;
        }
        .hf-preview-table-wrap {
            flex: 2.3;
            min-width: 340px;
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 10px;
            padding: 12px 18px;
        }
        .hf-preview-row {
            display: grid;
            grid-template-columns: 1.75fr repeat(8, 28px) 1.15fr;
            align-items: center;
            padding: 7px 0;
            border-bottom: 1px solid #F1F5F9;
            font-size: 0.82rem;
            color: #334155;
        }
        .hf-preview-row.header {
            color: #64748B;
            font-size: 0.72rem;
            font-weight: 500;
            padding-top: 2px;
            padding-bottom: 8px;
        }
        .hf-preview-row:last-child {
            border-bottom: none;
            padding-bottom: 2px;
        }
        .hf-chk {
            width: 19px;
            height: 19px;
            border-radius: 4px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 11px;
            font-weight: 700;
            color: #FFFFFF;
            margin: 0 auto;
        }
        .hf-chk-g { background: #10B981; }
        .hf-chk-b { background: #60A5FA; }
        .hf-chk-e { background: #E5E7EB; }
        .hf-streak-orange {
            text-align: right;
            color: #D97706;
            font-weight: 600;
            font-size: 0.76rem;
        }
        .hf-goal-gray {
            text-align: right;
            color: #64748B;
            font-size: 0.76rem;
        }
        .hf-preview-stats {
            flex: 0.85;
            min-width: 175px;
            display: flex;
            flex-direction: column;
            gap: 12px;
        }
        .hf-stat-box {
            flex: 1;
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 10px;
            padding: 12px 14px;
            text-align: center;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        .hf-stat-label {
            font-size: 0.78rem;
            color: #334155;
            font-weight: 600;
            margin-bottom: 6px;
        }
        .hf-bar-col {
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 4px;
        }
        .hf-bar-track {
            width: 10px;
            height: 44px;
            background: #E5E7EB;
            border-radius: 3px;
            display: flex;
            align-items: flex-end;
            overflow: hidden;
        }
        .hf-bar-fill {
            width: 100%;
            background: #10B981;
            border-radius: 3px;
        }
        .hf-bar-day {
            font-size: 0.65rem;
            color: #64748B;
            font-weight: 500;
        }
        /* Cards with equal min-height */
        .hf-card {
            background: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 12px;
            padding: 22px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.03);
            min-height: 165px;
            height: 100%;
        }
        .hf-icon-box {
            width: 38px;
            height: 38px;
            border-radius: 8px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 18px;
            margin-bottom: 12px;
        }
        .hf-step-badge {
            width: 32px;
            height: 32px;
            border-radius: 50%;
            background: #D1FAE5;
            color: #065F46;
            font-weight: 700;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 12px;
        }
        .hf-section-anchor {
            scroll-margin-top: 24px;
            padding-top: 56px;
        }
    </style>
    """, unsafe_allow_html=True)

    # ---- Top Navbar (Brand + Anchor Links + Sleek Login Button with right margin) ----
    nav_left, nav_mid, nav_right, _ = st.columns([2.2, 4.6, 0.9, 0.3], vertical_alignment="center")
    with nav_left:
        st.markdown("""
        <div style="padding: 12px 0 12px 32px;">
            <a href="#" class="hf-brand">
                <span class="hf-logo-box">✓</span>
                HabitFlow
                <span class="hf-badge-tag">Habit Tracker</span>
            </a>
        </div>
        """, unsafe_allow_html=True)
    with nav_mid:
        st.markdown("""
        <div style="padding: 14px 0;" class="hf-nav-links">
            <a href="#features">Features</a>
            <a href="#how-it-works">How It Works</a>
            <a href="#analytics">Analytics</a>
            <a href="#faq">FAQ</a>
        </div>
        """, unsafe_allow_html=True)
    with nav_right:
        if st.button("Log In", key="top_login_btn", type="primary", use_container_width=True):
            st.session_state["show_login"] = True
            st.rerun()

    # ---- Hero Section ----
    st.markdown("""
    <div class="hf-hero-wrap">
        <div class="hf-pill">✨ New: Cloud-Synced with Supabase</div>
        <div class="hf-h1">Build habits that actually stick.</div>
        <div class="hf-sub">
            Track daily routines, hit monthly goals, and visualize your progress in one simple,
            cloud-synced dashboard. No complex spreadsheets required.
        </div>
    </div>
    """, unsafe_allow_html=True)

    _, col_cta1, col_cta2, _ = st.columns([2.4, 1.4, 1.4, 2.4])
    with col_cta1:
        if st.button("Get Started — Log In →", key="hero_cta", type="primary", use_container_width=True):
            st.session_state["show_login"] = True
            st.rerun()
    with col_cta2:
        if st.button("See How It Works ↓", key="hero_how_btn", type="secondary", use_container_width=True):
            st.markdown('<meta http-equiv="refresh" content="0; url=#how-it-works">', unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center; background:#FAF9F5; padding: 0 5% 44px 5%;">
        <div class="hf-meta">⚡ Passwordless email OTP login &nbsp;•&nbsp; 30-day persistent session &nbsp;•&nbsp; Mobile &amp; desktop friendly</div>
        <div class="hf-preview-card">
            <div class="hf-window-bar">
                <div class="hf-window-dots">
                    <span class="hf-dot" style="background:#F87171;"></span>
                    <span class="hf-dot" style="background:#FBBF24;"></span>
                    <span class="hf-dot" style="background:#34D399;"></span>
                </div>
                <div class="hf-url-pill"></div>
                <div style="width:42px;"></div>
            </div>
            <div class="hf-preview-inner">
                <div class="hf-preview-title">My Daily Routines • September 2026</div>
                <div class="hf-preview-body">
                    <div class="hf-preview-table-wrap">
                        <div class="hf-preview-row header">
                            <div></div>
                            <div style="text-align:center;">Sun</div>
                            <div style="text-align:center;">Mon</div>
                            <div style="text-align:center;">Tue</div>
                            <div style="text-align:center;">Wed</div>
                            <div style="text-align:center;">Thu</div>
                            <div style="text-align:center;">Fri</div>
                            <div style="text-align:center;">Sat</div>
                            <div style="text-align:center;">Sun</div>
                            <div></div>
                        </div>
                        <div class="hf-preview-row">
                            <div>Morning Walk (30m)</div>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-b">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-b">✓</span>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-e"></span>
                            <div class="hf-streak-orange">18 Day Streak 🔥</div>
                        </div>
                        <div class="hf-preview-row">
                            <div>Drink 2L Water</div>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-e"></span>
                            <div class="hf-goal-gray">Goal: 20 days</div>
                        </div>
                        <div class="hf-preview-row">
                            <div>Read 20 Pages</div>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-b">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-b">✓</span>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-e"></span>
                            <div class="hf-goal-gray">Goal: 20 days</div>
                        </div>
                        <div class="hf-preview-row">
                            <div>Study Python</div>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-b">✓</span>
                            <span class="hf-chk hf-chk-b">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-e"></span>
                            <div class="hf-goal-gray">Goal: 20 days</div>
                        </div>
                        <div class="hf-preview-row">
                            <div>Workout &amp; Yoga</div>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-g">✓</span>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-e"></span>
                            <div class="hf-streak-orange">18 Day Streak 🔥</div>
                        </div>
                        <div class="hf-preview-row">
                            <div>Meditation</div>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-b">✓</span>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-e"></span>
                            <span class="hf-chk hf-chk-b">✓</span>
                            <span class="hf-chk hf-chk-e"></span>
                            <div class="hf-goal-gray">Goal: 20 days</div>
                        </div>
                    </div>
                    <div class="hf-preview-stats">
                        <div class="hf-stat-box">
                            <div class="hf-stat-label">Completion Rate</div>
                            <svg width="110" height="62" viewBox="0 0 110 62" style="margin:0 auto;">
                                <path d="M 13 54 A 42 42 0 0 1 97 54" fill="none" stroke="#E5E7EB" stroke-width="9" stroke-linecap="round"/>
                                <path d="M 13 54 A 42 42 0 0 1 88 26" fill="none" stroke="#10B981" stroke-width="9" stroke-linecap="round"/>
                                <text x="55" y="46" text-anchor="middle" font-size="16" font-weight="800" fill="#1E293B">84%</text>
                                <text x="55" y="58" text-anchor="middle" font-size="8.5" fill="#64748B">Completed</text>
                            </svg>
                        </div>
                        <div class="hf-stat-box">
                            <div class="hf-stat-label">Weekly Usage</div>
                            <div style="display:flex; justify-content:space-between; padding:4px 4px 0 4px;">
                                <div class="hf-bar-col"><div class="hf-bar-track"><div class="hf-bar-fill" style="height:68%;"></div></div><span class="hf-bar-day">M</span></div>
                                <div class="hf-bar-col"><div class="hf-bar-track"><div class="hf-bar-fill" style="height:40%;"></div></div><span class="hf-bar-day">T</span></div>
                                <div class="hf-bar-col"><div class="hf-bar-track"><div class="hf-bar-fill" style="height:90%;"></div></div><span class="hf-bar-day">W</span></div>
                                <div class="hf-bar-col"><div class="hf-bar-track"><div class="hf-bar-fill" style="height:48%;"></div></div><span class="hf-bar-day">T</span></div>
                                <div class="hf-bar-col"><div class="hf-bar-track"><div class="hf-bar-fill" style="height:78%;"></div></div><span class="hf-bar-day">F</span></div>
                                <div class="hf-bar-col"><div class="hf-bar-track"><div class="hf-bar-fill" style="height:60%;"></div></div><span class="hf-bar-day">S</span></div>
                                <div class="hf-bar-col"><div class="hf-bar-track"><div class="hf-bar-fill" style="height:42%;"></div></div><span class="hf-bar-day">Su</span></div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ---- SECTION: Features (Centered with clean margins) ----
    st.markdown('<div id="features" class="hf-section-anchor"></div>', unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center; font-size:2rem; font-weight:700; margin-bottom:26px; color:#111827;'>Core Features</h2>", unsafe_allow_html=True)
    _, feat_area, _ = st.columns([0.8, 8.4, 0.8])
    with feat_area:
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown("""
            <div class="hf-card">
                <div class="hf-icon-box" style="background:#ECFDF5; color:#059669;">✓</div>
                <h3 style="margin:0 0 8px 0; font-size:1.1rem; color:#111827;">1-Click Daily Check-Ins</h3>
                <p style="margin:0; color:#4B5563; font-size:0.9rem; line-height:1.5;">Check off routines instantly. Calendar grid updates in real time with streak counters.</p>
            </div>
            """, unsafe_allow_html=True)
        with c2:
            st.markdown("""
            <div class="hf-card">
                <div class="hf-icon-box" style="background:#EFF6FF; color:#2563EB;">📈</div>
                <h3 style="margin:0 0 8px 0; font-size:1.1rem; color:#111827;">Smart Monthly Analytics</h3>
                <p style="margin:0; color:#4B5563; font-size:0.9rem; line-height:1.5;">Track completion rates, active streaks, and monthly success matrices automatically.</p>
            </div>
            """, unsafe_allow_html=True)
        with c3:
            st.markdown("""
            <div class="hf-card">
                <div class="hf-icon-box" style="background:#EEF2FF; color:#4F46E5;">☁️</div>
                <h3 style="margin:0 0 8px 0; font-size:1.1rem; color:#111827;">Secure Cloud Sync</h3>
                <p style="margin:0; color:#4B5563; font-size:0.9rem; line-height:1.5;">Powered by Supabase PostgreSQL. Safely saved and ready to export to CSV anytime.</p>
            </div>
            """, unsafe_allow_html=True)

    # ---- SECTION: How It Works (Centered with clean margins) ----
    st.markdown('<div id="how-it-works" class="hf-section-anchor"></div>', unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center; font-size:2rem; font-weight:700; margin-bottom:26px; color:#111827;'>How It Works — Simple in 3 Steps</h2>", unsafe_allow_html=True)
    _, how_area, _ = st.columns([0.8, 8.4, 0.8])
    with how_area:
        s1, s2, s3 = st.columns(3)
        with s1:
            st.markdown("""
            <div class="hf-card">
                <div class="hf-step-badge">1</div>
                <h4 style="margin:0 0 6px 0; color:#111827;">Log In via Email OTP</h4>
                <p style="margin:0; color:#4B5563; font-size:0.9rem; line-height:1.5;">Enter your Gmail and get a 6-digit code. No passwords to remember.</p>
            </div>
            """, unsafe_allow_html=True)
        with s2:
            st.markdown("""
            <div class="hf-card">
                <div class="hf-step-badge">2</div>
                <h4 style="margin:0 0 6px 0; color:#111827;">Set Habits &amp; Goals</h4>
                <p style="margin:0; color:#4B5563; font-size:0.9rem; line-height:1.5;">Start with 10 pre-loaded habits or customize your own targets.</p>
            </div>
            """, unsafe_allow_html=True)
        with s3:
            st.markdown("""
            <div class="hf-card">
                <div class="hf-step-badge">3</div>
                <h4 style="margin:0 0 6px 0; color:#111827;">Check Off &amp; Build Momentum</h4>
                <p style="margin:0; color:#4B5563; font-size:0.9rem; line-height:1.5;">Mark daily progress and watch your consistency grow.</p>
            </div>
            """, unsafe_allow_html=True)

    # ---- SECTION: Analytics ----
    st.markdown('<div id="analytics" class="hf-section-anchor"></div>', unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center; font-size:2rem; font-weight:700; margin-bottom:26px; color:#111827;'>Progress &amp; Analytics</h2>", unsafe_allow_html=True)
    st.markdown("""
    <div style="padding: 0 5%;">
        <div class="hf-card" style="text-align:center; max-width:820px; margin:0 auto; min-height:auto;">
            <h3 style="margin-top:0; color:#111827;">Automatic Completion Metrics</h3>
            <p style="color:#4B5563; font-size:0.95rem; margin-bottom:20px;">Visual charts compute your monthly success rate, active streaks, and weekly frequency in real time.</p>
            <div style="display:flex; justify-content:space-around; gap:16px; flex-wrap:wrap;">
                <div style="background:#F0FDF4; padding:16px; border-radius:8px; min-width:180px;">
                    <span style="font-size:1.8rem; font-weight:bold; color:#059669;">84%</span><br>
                    <span style="color:#4B5563; font-size:0.85rem;">Monthly Score</span>
                </div>
                <div style="background:#EFF6FF; padding:16px; border-radius:8px; min-width:180px;">
                    <span style="font-size:1.8rem; font-weight:bold; color:#1D4ED8;">18 Days 🔥</span><br>
                    <span style="color:#4B5563; font-size:0.85rem;">Longest Streak</span>
                </div>
                <div style="background:#FDF2F8; padding:16px; border-radius:8px; min-width:180px;">
                    <span style="font-size:1.8rem; font-weight:bold; color:#BE185D;">24 Days</span><br>
                    <span style="color:#4B5563; font-size:0.85rem;">Average Habit Goal</span>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ---- SECTION: FAQ (Centered with clean margins) ----
    st.markdown('<div id="faq" class="hf-section-anchor"></div>', unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center; font-size:2rem; font-weight:700; margin-bottom:26px; color:#111827;'>Frequently Asked Questions</h2>", unsafe_allow_html=True)
    _, faq_col, _ = st.columns([1.2, 4.6, 1.2])
    with faq_col:
        with st.expander("🔑 Do I need to create a password?"):
            st.write("No! We use secure, passwordless Gmail OTP authentication. Enter your email, check your inbox for a 6-digit code, and you are logged in instantly.")
        with st.expander("☁️ Will my data stay saved if I close the app?"):
            st.write("Yes. Your routines, check-ins, and goals are securely stored in a cloud Supabase PostgreSQL database. Your session stays logged in for 30 days automatically.")
        with st.expander("📱 Does this work on mobile devices?"):
            st.write("Yes! The interface is fully responsive on iOS and Android browsers.")
        with st.expander("📥 Can I back up or export my data?"):
            st.write("Yes. Use the built-in 'Download CSV' button in your dashboard to save your monthly history anytime.")

    # ---- Footer CTA ----
    st.markdown("<hr style='border-color:#E5E7EB; margin:48px 5% 32px 5%;'>", unsafe_allow_html=True)
    st.markdown("<div style='text-align:center;'><h3 style='font-size:1.5rem; font-weight:700; color:#111827; margin-bottom:16px;'>Ready to build better habits?</h3></div>", unsafe_allow_html=True)
    _, col_f_btn, _ = st.columns([2.2, 1.6, 2.2])
    with col_f_btn:
        if st.button("Start Tracking Now — Log In", key="bottom_cta_btn", type="primary", use_container_width=True):
            st.session_state["show_login"] = True
            st.rerun()
    st.markdown("<p style='text-align:center; font-size:0.85rem; color:#6B7280; margin-top:24px;'>© 2026 HabitFlow • Private Cloud App</p>", unsafe_allow_html=True)