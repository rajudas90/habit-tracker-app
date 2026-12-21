import calendar
import datetime
import time
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import extra_streamlit_components as stx
import database as db
from home import render_home_page

# ---------------------------------------------------------
# Page Config & Pastel Theme CSS (Matches Your Google Sheet)
# ---------------------------------------------------------
st.set_page_config(
    page_title="Habit Tracker",
    page_icon="✅",
    layout="wide",
)

# Exact pastel colors from your Google Sheet
WEEK_COLORS = {
    1: "#fad5be",  # Soft Peach
    2: "#efd2e0",  # Soft Pink
    3: "#cae6ed",  # Soft Sky Blue
    4: "#fff0c2",  # Soft Butter Yellow
    5: "#d9ead3",  # Soft Sage Green
}
COLOR_GRAY = "#ebeff2"
COLOR_DARK = "#1E293B"

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 3.2rem;
            padding-bottom: 2rem;
            max-width: 98%;
        }
        .sheet-box {
            border: 2px solid #000000;
            background: #ffffff;
            text-align: center;
            margin-bottom: 10px;
        }
        .sheet-title {
            font-size: 22px;
            font-weight: 800;
            padding: 14px 8px;
            border-bottom: 2px solid #000000;
            letter-spacing: 0.5px;
        }
        .sheet-month {
            font-size: 16px;
            font-weight: 700;
            padding: 8px;
        }
        .section-hdr {
            border: 2px solid #000000;
            border-bottom: 1px solid #000000;
            background: #fad5be;
            font-weight: 800;
            font-size: 13px;
            text-align: center;
            padding: 7px 6px;
            letter-spacing: 0.4px;
        }
        .top10-box {
            border: 2px solid #000000;
            background: #ffffff;
            margin-top: 8px;
        }
        .top10-row {
            display: flex;
            border-bottom: 1px solid #d1d5db;
            padding: 5px 10px;
            font-size: 13px;
            color: #1e293b;
        }
        .top10-rank {
            width: 26px;
            font-weight: 700;
        }
        .top10-text {
            flex: 1;
            text-align: center;
            font-weight: 500;
        }
        .overview-table {
            width: 100%;
            border-collapse: collapse;
            border: 2px solid #000000;
            font-size: 12px;
            text-align: center;
        }
        .overview-table th, .overview-table td {
            border: 1px solid #cbd5e1;
            padding: 4px 2px;
        }
        .wk-prog-bar {
            height: 10px;
            border-radius: 2px;
            margin: 3px 4px;
            background: #f1f5f9;
            overflow: hidden;
        }
        .wk-prog-fill {
            height: 100%;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Initialize DB
# ---------------------------------------------------------
db.init_db()

# ---------------------------------------------------------
# Session State & Persistent Cookie Setup
# ---------------------------------------------------------
cookie_manager = stx.CookieManager(key="habit_cookies")

if "user_id" not in st.session_state:
    st.session_state.user_id = None
    st.session_state.username = None
if "show_login" not in st.session_state:
    st.session_state["show_login"] = False
if "pending_otp" not in st.session_state:
    st.session_state.pending_otp = None
    st.session_state.pending_email = None
    st.session_state.otp_time = 0

# Give CookieManager one quick render cycle to read cookies from the browser
cookies = cookie_manager.get_all()
cookie_token = cookies.get("habit_auth_token") if cookies else None

if st.session_state.user_id is None and cookie_token:
    saved_user = db.get_user_by_token(cookie_token)
    if saved_user:
        st.session_state.user_id = saved_user["id"]
        st.session_state.username = saved_user["username"]
        st.session_state["show_login"] = False
        st.rerun()
    else:
        cookie_manager.delete("habit_auth_token")

# ---------------------------------------------------------
# Route 1: Public Landing Page (Home)
# ---------------------------------------------------------
if st.session_state.user_id is None and not st.session_state["show_login"]:
    render_home_page()
    st.stop()

# ---------------------------------------------------------
# Route 2: Passwordless Gmail Login + 6-Digit OTP
# ---------------------------------------------------------
if st.session_state.user_id is None and st.session_state["show_login"]:
    if st.button("← Back to Home", key="back_to_home"):
        st.session_state["show_login"] = False
        st.session_state.pending_otp = None
        st.session_state.pending_email = None
        st.session_state.demo_otp_notice = None
        st.rerun()

    st.markdown(
        """
        <div style="max-width:440px; margin:20px auto 12px auto; text-align:center;">
            <h1 style="margin-bottom:6px;">Habit Tracker</h1>
            <p style="color:#64748B;">Sign in with your Gmail / Email ID using a 6-digit one-time code.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    _, col_auth, _ = st.columns([1, 1.3, 1])
    with col_auth:
        if st.session_state.pending_otp is None:
            with st.form("otp_request_form"):
                email_input = st.text_input(
                    "Email ID (Gmail)",
                    placeholder="e.g., yourname@gmail.com",
                )
                if st.form_submit_button("Send OTP", use_container_width=True):
                    cleaned = email_input.strip().lower()
                    if not db.is_valid_email(cleaned):
                        st.error("Please enter a valid email address (e.g., name@gmail.com).")
                    else:
                        otp = db.generate_otp()
                        try:
                            sender_email = st.secrets["EMAIL_SENDER"]
                            app_password = st.secrets["EMAIL_APP_PASSWORD"]
                            has_email_secrets = True
                        except Exception:
                            sender_email = None
                            app_password = None
                            has_email_secrets = False

                        if has_email_secrets:
                            sent, err_msg = db.send_otp_email(
                                cleaned,
                                otp,
                                sender_email,
                                app_password,
                            )
                            if sent:
                                st.session_state.pending_otp = otp
                                st.session_state.pending_email = cleaned
                                st.session_state.otp_time = time.time()
                                st.rerun()
                            else:
                                st.error(f"Could not send OTP email: {err_msg}")
                        else:
                            # Fallback when running locally without secrets.toml
                            st.session_state.pending_otp = otp
                            st.session_state.pending_email = cleaned
                            st.session_state.otp_time = time.time()
                            st.session_state.demo_otp_notice = otp
                            st.rerun()
        else:
            st.info(f"Enter the 6-digit OTP sent to **{st.session_state.pending_email}**")
            if st.session_state.get("demo_otp_notice"):
                st.warning(f"Local Test Mode (no Gmail secret set yet) — OTP: **{st.session_state.demo_otp_notice}**")

            with st.form("otp_verify_form"):
                entered_otp = st.text_input("6-Digit OTP", max_chars=6, placeholder="123456")
                c_ver, c_back = st.columns(2)
                with c_ver:
                    verify_clicked = st.form_submit_button("Verify & Log In", use_container_width=True)
                with c_back:
                    back_clicked = st.form_submit_button("Change Email", use_container_width=True)

                if back_clicked:
                    st.session_state.pending_otp = None
                    st.session_state.pending_email = None
                    st.session_state.demo_otp_notice = None
                    st.rerun()

                if verify_clicked:
                    if time.time() - st.session_state.otp_time > 600:
                        st.error("OTP expired (10-minute limit). Please click Change Email and request a new code.")
                        st.session_state.pending_otp = None
                    elif entered_otp.strip() == st.session_state.pending_otp:
                        uid = db.get_or_create_email_user(st.session_state.pending_email)
                        token = db.create_session_token(uid)
                        expires_at = datetime.datetime.now() + datetime.timedelta(days=30)
                        cookie_manager.set("habit_auth_token", token, expires_at=expires_at)
                        st.session_state.user_id = uid
                        st.session_state.username = st.session_state.pending_email
                        st.session_state["show_login"] = False
                        st.session_state.pending_otp = None
                        st.session_state.pending_email = None
                        st.session_state.demo_otp_notice = None
                        time.sleep(1.0)
                        st.rerun()
                    else:
                        st.error("Incorrect OTP. Please try again.")
    st.stop()

# ---------------------------------------------------------
# Route 3: Logged-In Dashboard
# ---------------------------------------------------------
user_id = st.session_state.user_id

# Sidebar: Add / Delete Habits & Reset Month (Keeps Main Canvas Clean!)
with st.sidebar:
    st.write(f"Signed in as: **{st.session_state.username}**")
    if st.button("Log Out", use_container_width=True):
        if cookie_token:
            db.delete_session_token(cookie_token)
            cookie_manager.delete("habit_auth_token")
        st.session_state.user_id = None
        st.session_state.username = None
        st.session_state["show_login"] = False
        time.sleep(0.3)
        st.rerun()
    st.divider()
    st.header("Manage Habits")
    with st.form("add_habit_form", clear_on_submit=True):
        new_habit_name = st.text_input("New Habit Name", placeholder="e.g., Stretching")
        new_habit_goal = st.number_input("Monthly Goal", min_value=1, max_value=31, value=20, step=1)
        if st.form_submit_button("Add Habit", use_container_width=True):
            if new_habit_name.strip():
                db.save_habit(user_id, new_habit_name, new_habit_goal)
                st.rerun()

    habits_list = db.get_habits(user_id)
    if habits_list:
        habit_options = {f"{h['name']} ({h['goal']})": h["id"] for h in habits_list}
        to_delete = st.selectbox("Remove Habit", list(habit_options.keys()))
        if st.button("Delete Selected", use_container_width=True):
            db.delete_habit(habit_options[to_delete])
            st.rerun()

    st.divider()
    reset_trigger = st.button("Reset Month Checkboxes", use_container_width=True)

# ---------------------------------------------------------
# Calendar Settings (Top-Left Sheet Header Block)
# ---------------------------------------------------------
today = datetime.date.today()
month_names = [calendar.month_name[m].upper() for m in range(1, 13)]

top_left, top_mid, top_right = st.columns([1.15, 3.4, 1.35])

with top_left:
    selected_year = st.session_state.get("year_sel", today.year)
    selected_month_name = st.session_state.get("month_sel", month_names[today.month - 1])

    st.markdown(
        f"""
        <div class="sheet-box">
            <div class="sheet-title">HABIT TRACKER</div>
            <div class="sheet-month">-{selected_month_name}-</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div style="border:2px solid #000; border-bottom:1px solid #000; background:#efd2e0; text-align:center; font-weight:800; font-size:12px; padding:4px;">CALENDAR SETTING</div>',
        unsafe_allow_html=True,
    )
    c_yr, c_mo = st.columns([1.15, 1.35])
    with c_yr:
        selected_year = st.number_input("YEAR", min_value=2024, max_value=2035, value=today.year, step=1, key="year_sel", label_visibility="collapsed")
    with c_mo:
        selected_month_name = st.selectbox("MONTH", month_names, index=today.month - 1, key="month_sel", label_visibility="collapsed")

selected_month = month_names.index(selected_month_name) + 1
days_in_month = calendar.monthrange(selected_year, selected_month)[1]
day_cols = [str(d) for d in range(1, days_in_month + 1)]

if reset_trigger:
    db.reset_month_checkins(user_id, selected_year, selected_month)
    st.rerun()

# Load Habits & Check-ins
habits = db.get_habits(user_id)
checkins = db.get_month_checkins(user_id, selected_year, selected_month)

if not habits:
    st.info("No habits yet! Add a habit using the sidebar on the left.")
    st.stop()

rows = []
for h in habits:
    row = {"_habit_id": h["id"], "DAILY HABIT": h["name"], "GOALS": h["goal"]}
    for d in range(1, days_in_month + 1):
        row[str(d)] = checkins.get((h["id"], d), False)
    rows.append(row)
df = pd.DataFrame(rows)

num_habits = len(df)
daily_completed = [int(df[str(d)].sum()) for d in range(1, days_in_month + 1)]
daily_pct = [round((c / num_habits) * 100, 1) if num_habits > 0 else 0 for c in daily_completed]
total_completed = sum(daily_completed)
total_target = int(df["GOALS"].sum())
total_left = max(0, total_target - total_completed)
overall_pct = round((total_completed / total_target) * 100, 1) if total_target > 0 else 0.0

# ---------------------------------------------------------
# Top-Middle: Smooth Area Chart (HABIT TRACKER GRAPH)
# ---------------------------------------------------------
with top_mid:
    fig_area = go.Figure()
    fig_area.add_trace(
        go.Scatter(
            x=list(range(1, days_in_month + 1)),
            y=daily_pct,
            mode="lines+markers",
            line=dict(color="#fad5be", width=2.5, shape="spline"),
            marker=dict(color="#fad5be", size=6),
            fill="tozeroy",
            fillcolor="rgba(250, 213, 190, 0.35)",
            hovertemplate="Day %{x}: %{y}%<extra></extra>",
        )
    )
    fig_area.update_layout(
        title=dict(text="<b>HABIT TRACKER GRAPH</b>", x=0.5, font=dict(size=15, color=COLOR_DARK)),
        height=230,
        margin=dict(l=35, r=15, t=38, b=20),
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        yaxis=dict(range=[0, 115], ticksuffix="%", gridcolor="#e5e7eb", dtick=25),
        xaxis=dict(showticklabels=False, showgrid=False),
    )
    st.plotly_chart(fig_area, use_container_width=True, config={"displayModeBar": False})

# ---------------------------------------------------------
# Top-Right: Donut Chart (OVERVIEW DAILY PROGRESS)
# ---------------------------------------------------------
with top_right:
    st.markdown('<div class="section-hdr">OVERVIEW DAILY PROGRESS</div>', unsafe_allow_html=True)
    fig_donut = go.Figure(
        data=[
            go.Pie(
                labels=["COMPLETED", "LEFT"],
                values=[total_completed, total_left if total_left > 0 or total_completed > 0 else 1],
                hole=0.62,
                marker=dict(colors=["#fad5be", COLOR_GRAY]),
                textinfo="none",
                hovertemplate="%{label}: %{value} (%{percent})<extra></extra>",
            )
        ]
    )
    fig_donut.update_layout(
        height=185,
        margin=dict(l=5, r=5, t=10, b=25),
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.18, xanchor="center", x=0.5, font=dict(size=11)),
        paper_bgcolor="#ffffff",
    )
    st.plotly_chart(fig_donut, use_container_width=True, config={"displayModeBar": False})

# ---------------------------------------------------------
# Middle Row: WEEK 1-5 Overview Matrix + TOP 10 DAILY HABITS
# ---------------------------------------------------------
mid_left, mid_right = st.columns([4.55, 1.35])

with mid_left:
    weeks = {}
    for d in range(1, days_in_month + 1):
        wk_num = min(5, ((d - 1) // 7) + 1)
        weeks.setdefault(wk_num, []).append(d)

    wk_hdr_cells = ""
    day_hdr_cells = ""
    bar_cells = ""
    comp_cells = ""
    goal_cells = ""
    left_cells = ""
    wk_prog_cells = ""

    for wk, d_list in weeks.items():
        col_bg = WEEK_COLORS[wk]
        span = len(d_list)
        wk_hdr_cells += f'<th colspan="{span}" style="background:{col_bg}; font-weight:800; padding:6px;">WEEK {wk}</th>'
        wk_comp = 0
        wk_goal = span * num_habits

        for d in d_list:
            dow_str = datetime.date(selected_year, selected_month, d).strftime("%a")
            day_hdr_cells += f'<th style="background:{col_bg}; font-weight:600; font-size:10px;">{dow_str}<br>{d}</th>'
            c_val = daily_completed[d - 1]
            g_val = num_habits
            l_val = max(0, g_val - c_val)
            wk_comp += c_val
            bar_h = int((c_val / g_val) * 65) if g_val > 0 else 0

            bar_cells += (
                f'<td style="vertical-align:bottom; height:72px; border:none; padding:2px;">'
                f'<div style="width:75%; height:{bar_h}px; background:{col_bg}; margin:0 auto;"></div></td>'
            )
            comp_cells += f"<td>{c_val}</td>"
            goal_cells += f"<td>{g_val}</td>"
            left_cells += f"<td>{l_val}</td>"

        wk_pct = int(round((wk_comp / wk_goal) * 100)) if wk_goal > 0 else 0
        wk_prog_cells += (
            f'<td colspan="{span}" style="font-size:11px; font-weight:700; padding:4px;">'
            f'{wk_comp}/{wk_goal}<br>{wk_pct}%'
            f'<div class="wk-prog-bar"><div class="wk-prog-fill" style="width:{wk_pct}%; background:{col_bg};"></div></div>'
            f'</td>'
        )

    overview_html = f"""
    <table class="overview-table">
        <tr>
            <th rowspan="2" style="background:{COLOR_GRAY}; width:165px; font-size:14px; font-weight:800;">OVERVIEW</th>
            {wk_hdr_cells}
        </tr>
        <tr>{day_hdr_cells}</tr>
        <tr>
            <td style="font-weight:800; font-size:13px; padding:8px;">
                GOAL PROGRESS<br><br>
                <span style="font-size:15px;">{total_completed}/{total_target}</span><br>
                <span style="font-size:14px;">{overall_pct}%</span>
            </td>
            {bar_cells}
        </tr>
        <tr><td style="font-weight:700; background:#f8fafc;">COMPLETED</td>{comp_cells}</tr>
        <tr><td style="font-weight:700; background:#f8fafc;">GOAL</td>{goal_cells}</tr>
        <tr><td style="font-weight:700; background:#f8fafc;">LEFT</td>{left_cells}</tr>
        <tr><td style="font-weight:700; background:#f8fafc;">WEEKLY PROGRESS</td>{wk_prog_cells}</tr>
    </table>
    """
    st.markdown(overview_html, unsafe_allow_html=True)

with mid_right:
    calc_df = df.copy()
    calc_df["COMPLETED"] = calc_df[day_cols].sum(axis=1)
    calc_df["PCT"] = (calc_df["COMPLETED"] / calc_df["GOALS"] * 100).round(0).astype(int)
    top_10 = calc_df.sort_values(by="PCT", ascending=False).head(10).reset_index(drop=True)

    rows_html = ""
    for i in range(10):
        if i < len(top_10):
            txt = f"{top_10.loc[i, 'DAILY HABIT']} - {top_10.loc[i, 'PCT']}%"
        else:
            txt = "&nbsp;"
        bg = "#f8fafc" if i % 2 == 0 else "#ffffff"
        rows_html += f'<div class="top10-row" style="background:{bg};"><div class="top10-rank">{i+1}</div><div class="top10-text">{txt}</div></div>'

    st.markdown(
        f'<div class="section-hdr" style="margin-top:0;">TOP 10 DAILY HABITS</div><div class="top10-box" style="margin-top:0;">{rows_html}</div>',
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------
# Bottom Row: Interactive Daily Habit Check-In Grid + Right Summary Bars
# ---------------------------------------------------------
st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
bot_left, bot_right = st.columns([4.55, 1.35])

with bot_left:
    column_config = {
        "_habit_id": None,
        "DAILY HABIT": st.column_config.TextColumn("DAILY HABIT", width=150, disabled=True),
        "GOALS": st.column_config.NumberColumn("GOALS", min_value=1, max_value=31, step=1, width=55),
    }
    for d in day_cols:
        column_config[d] = st.column_config.CheckboxColumn(d, width=32)

    edited_df = st.data_editor(
        df,
        column_config=column_config,
        use_container_width=True,
        hide_index=True,
        key=f"editor_{selected_year}_{selected_month}",
    )

    # Save edits directly to database
    changed = False
    for i in range(len(df)):
        h_id = int(df.loc[i, "_habit_id"])
        h_name = str(df.loc[i, "DAILY HABIT"])
        if int(edited_df.loc[i, "GOALS"]) != int(df.loc[i, "GOALS"]):
            db.save_habit(user_id, h_name, int(edited_df.loc[i, "GOALS"]))
            changed = True
        for d_str in day_cols:
            if bool(edited_df.loc[i, d_str]) != bool(df.loc[i, d_str]):
                db.set_checkin(h_id, selected_year, selected_month, int(d_str), bool(edited_df.loc[i, d_str]))
                changed = True
    if changed:
        st.rerun()

with bot_right:
    right_summary = calc_df[["COMPLETED", "GOALS", "PCT"]].copy()
    right_summary["LEFT"] = (right_summary["GOALS"] - right_summary["COMPLETED"]).clip(lower=0)
    right_summary = right_summary[["COMPLETED", "LEFT", "PCT"]]
    st.dataframe(
        right_summary,
        use_container_width=True,
        hide_index=True,
        column_config={
            "PCT": st.column_config.ProgressColumn("PROGRESS", min_value=0, max_value=100, format="%d%%")
        },
    )

# CSV Export
export_df = calc_df.drop(columns=["_habit_id"])
csv_data = export_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Monthly CSV Backup",
    data=csv_data,
    file_name=f"Habit_Tracker_{selected_month_name}_{selected_year}.csv",
    mime="text/csv",
)