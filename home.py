import streamlit as st


def render_home_page():
    # Smooth-scroll CSS & sticky nav styling
    st.markdown("""
    <style>
    html {
        scroll-behavior: smooth !important;
    }
    .sticky-nav {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        background-color: rgba(250, 250, 249, 0.95);
        backdrop-filter: blur(8px);
        z-index: 1000;
        border-bottom: 1px solid #E7E5E4;
        padding: 12px 40px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .nav-brand {
        font-weight: 700;
        font-size: 1.3rem;
        color: #111827;
        display: flex;
        align-items: center;
        gap: 8px;
        text-decoration: none !important;
    }
    .nav-links {
        display: flex;
        gap: 24px;
    }
    .nav-link {
        color: #4B5563 !important;
        text-decoration: none !important;
        font-weight: 500;
        font-size: 0.95rem;
    }
    .nav-link:hover {
        color: #10B981 !important;
    }
    section[id] {
        scroll-margin-top: 85px;
        padding-top: 60px;
        padding-bottom: 60px;
    }
    .card {
        background-color: #FFFFFF;
        border: 1px solid #E7E5E4;
        border-radius: 12px;
        padding: 24px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        margin-bottom: 16px;
    }
    .step-badge {
        background-color: #D1FAE5;
        color: #065F46;
        font-weight: bold;
        border-radius: 50%;
        width: 32px;
        height: 32px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 12px;
    }
    </style>
    """, unsafe_allow_html=True)

    # Top Sticky Navbar
    st.markdown("""
    <div class="sticky-nav">
        <a href="#" class="nav-brand">🟢 HabitFlow <span style="font-size: 0.8rem; font-weight: normal; background:#F3F4F6; padding: 2px 6px; border-radius: 4px; color:#6B7280;">Habit Tracker</span></a>
        <div class="nav-links">
            <a href="#features" class="nav-link">Features</a>
            <a href="#how-it-works" class="nav-link">How It Works</a>
            <a href="#analytics" class="nav-link">Analytics</a>
            <a href="#faq" class="nav-link">FAQ</a>
        </div>
        <div style="width: 80px;"></div>
    </div>
    <div style="height: 70px;"></div>
    """, unsafe_allow_html=True)

    # Top Right Login Button
    _, col_nav_right = st.columns([7, 1])
    with col_nav_right:
        if st.button("Log In", key="top_login_btn", type="primary"):
            st.session_state["show_login"] = True
            st.rerun()

    # Hero Section
    st.markdown("<div style='text-align: center; margin-top: 40px;'>", unsafe_allow_html=True)
    st.markdown("<span style='background-color: #D1FAE5; color: #065F46; padding: 6px 14px; border-radius: 9999px; font-weight: 500; font-size: 0.85rem;'>✨ New: Cloud-Synced with Supabase</span>", unsafe_allow_html=True)
    st.markdown("<h1 style='font-size: 2.8rem; font-weight: 800; color: #111827; margin-top: 15px; margin-bottom: 15px;'>Build habits that actually stick.</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size: 1.15rem; color: #4B5563; max-width: 680px; margin: 0 auto 25px auto; line-height: 1.6;'>Track daily routines, hit monthly goals, and visualize your progress in one simple, cloud-synced dashboard. No complex spreadsheets required.</p>", unsafe_allow_html=True)

    col_hero_btn1, col_hero_btn2 = st.columns([1, 1])
    with col_hero_btn1:
        if st.button("Get Started — Log In →", key="hero_cta", type="primary", use_container_width=True):
            st.session_state["show_login"] = True
            st.rerun()
    with col_hero_btn2:
        st.button("Watch Quick Tour ▷", key="tour_btn", use_container_width=True)

    st.markdown("<p style='font-size: 0.85rem; color: #6B7280; margin-top: 15px;'>⚡ Passwordless email OTP login • 30-day persistent session • Mobile & desktop friendly</p>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # Preview Image (replace path once you save a real screenshot)
    # st.image("assets/dashboard-preview.png", caption="Interactive Habits Dashboard Preview", use_container_width=True)

    st.markdown("<hr style='border-color: #E7E5E4; margin: 50px 0;'>", unsafe_allow_html=True)

    # Features
    st.markdown("<section id='features'>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; font-size: 2rem; font-weight: 700; margin-bottom: 30px;'>Core Features</h2>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="card"><h3 style="margin-top:0; font-size:1.15rem;">✅ 1-Click Daily Check-Ins</h3><p style="color:#4B5563; font-size:0.9rem;">Check off routines instantly. Calendar grid updates in real time with streak counters.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="card"><h3 style="margin-top:0; font-size:1.15rem;">📈 Smart Monthly Analytics</h3><p style="color:#4B5563; font-size:0.9rem;">Track completion rates, active streaks, and monthly success matrices automatically.</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="card"><h3 style="margin-top:0; font-size:1.15rem;">☁️ Secure Cloud Sync</h3><p style="color:#4B5563; font-size:0.9rem;">Powered by Supabase PostgreSQL. Your habits are safely saved and ready to export to CSV.</p></div>', unsafe_allow_html=True)
    st.markdown("</section>", unsafe_allow_html=True)

    # How It Works
    st.markdown("<section id='how-it-works'>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; font-size: 2rem; font-weight: 700; margin-bottom: 30px;'>How It Works — Simple in 3 Steps</h2>", unsafe_allow_html=True)
    s1, s2, s3 = st.columns(3)
    with s1:
        st.markdown('<div class="card"><div class="step-badge">1</div><h4 style="margin-top:0;">Log In via Email OTP</h4><p style="color:#4B5563; font-size:0.9rem;">Enter your Gmail, get a 6-digit code. No passwords to remember.</p></div>', unsafe_allow_html=True)
    with s2:
        st.markdown('<div class="card"><div class="step-badge">2</div><h4 style="margin-top:0;">Set Habits & Goals</h4><p style="color:#4B5563; font-size:0.9rem;">Start with 10 pre-loaded habits or customize your own targets.</p></div>', unsafe_allow_html=True)
    with s3:
        st.markdown('<div class="card"><div class="step-badge">3</div><h4 style="margin-top:0;">Check Off & Build Momentum</h4><p style="color:#4B5563; font-size:0.9rem;">Mark daily progress and watch your consistency grow.</p></div>', unsafe_allow_html=True)
    st.markdown("</section>", unsafe_allow_html=True)

    # Analytics
    st.markdown("<section id='analytics'>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; font-size: 2rem; font-weight: 700; margin-bottom: 30px;'>Progress & Analytics</h2>", unsafe_allow_html=True)
    st.markdown("""
    <div class="card" style="text-align: center; max-width: 800px; margin: 0 auto;">
        <h3 style="margin-top:0;">Automatic Completion Metrics</h3>
        <p style="color:#4B5563; font-size:0.95rem; margin-bottom: 20px;">Visual charts compute your monthly success rate, active streaks, and weekly frequency in real time.</p>
        <div style="display:flex; justify-content:space-around; gap:16px; flex-wrap:wrap;">
            <div style="background:#F0FDF4; padding:16px; border-radius:8px; min-width:180px;">
                <span style="font-size:1.8rem; font-weight:bold; color:#15803D;">84%</span><br>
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
    """, unsafe_allow_html=True)
    st.markdown("</section>", unsafe_allow_html=True)

    # FAQ
    st.markdown("<section id='faq'>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; font-size: 2rem; font-weight: 700; margin-bottom: 30px;'>Frequently Asked Questions</h2>", unsafe_allow_html=True)
    with st.expander("🔑 Do I need to create a password?"):
        st.write("No! We use secure, passwordless Gmail OTP authentication. Enter your email, check your inbox for a 6-digit code, and you are logged in instantly.")
    with st.expander("☁️ Will my data stay saved if I close the app?"):
        st.write("Yes. Your routines, check-ins, and goals are securely stored in a cloud Supabase PostgreSQL database. Your session stays logged in for 30 days automatically.")
    with st.expander("📱 Does this work on mobile devices?"):
        st.write("Yes! The interface is fully responsive on iOS and Android browsers.")
    with st.expander("📥 Can I back up or export my data?"):
        st.write("Yes. Use the built-in 'Download CSV' button in your dashboard to save your monthly history anytime.")
    st.markdown("</section>", unsafe_allow_html=True)

    # Footer
    st.markdown("<hr style='border-color: #E7E5E4; margin: 40px 0;'>", unsafe_allow_html=True)
    st.markdown("<div style='text-align: center; padding-bottom: 40px;'><h3 style='font-size: 1.5rem; font-weight: 700;'>Ready to build better habits?</h3></div>", unsafe_allow_html=True)
    _, col_f_btn, _ = st.columns([2, 2, 2])
    with col_f_btn:
        if st.button("Start Tracking Now — Log In", key="bottom_cta_btn", type="primary", use_container_width=True):
            st.session_state["show_login"] = True
            st.rerun()
    st.markdown("<p style='text-align: center; font-size: 0.85rem; color: #6B7280; margin-top: 20px;'>© 2026 HabitFlow • Private Cloud App</p>", unsafe_allow_html=True)