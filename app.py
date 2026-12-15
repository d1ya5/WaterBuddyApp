import datetime as dt
import random
from pathlib import Path
import streamlit as st


st.set_page_config(page_title="WaterBuddy", page_icon="💧", layout="centered")

AGE_GROUPS = {
    "Children": {"years": "4–8 years", "goal": 1200, "range": "About 1,200 ml"},
    "Teens": {"years": "9–13 years", "goal": 1700, "range": "About 1,700 ml"},
    "Adults": {"years": "14–64 years", "goal": 2250, "range": "2,000–2,500 ml"},
    "Seniors": {"years": "65+ years", "goal": 1850, "range": "1,700–2,000 ml"},
    "Children": {"years": "6–12 years", "goal": 1600, "range": "About 1,600 ml"},
    "Teens": {"years": "13–18 years", "goal": 2100, "range": "About 2,100 ml"},
    "Adults": {"years": "19–64 years", "goal": 2500, "range": "About 2,500 ml"},
    "Seniors": {"years": "65+ years", "goal": 1800, "range": "About 1,800 ml"},
}
HYDRATION_TIPS = [
    "Keep a glass of water where you can see it.",
    "Take a few sips when you switch tasks.",
    "Drink water with your meals and snacks.",
    "Carry a refillable bottle when you go out.",
]

if "page" not in st.session_state:
    st.session_state.update(page="welcome", age_group="Adults", daily_goal=2250,
                            water_intake=0, last_date=dt.date.today().isoformat())
    st.session_state.update(page="welcome", age_group="Adults", daily_goal=2500,
                            water_intake=0, last_date=dt.date.today().isoformat(),
                            daily_tip=random.choice(HYDRATION_TIPS))
if "daily_tip" not in st.session_state:
    st.session_state.daily_tip = random.choice(HYDRATION_TIPS)
if st.session_state.last_date != dt.date.today().isoformat():
    st.session_state.water_intake = 0
    st.session_state.last_date = dt.date.today().isoformat()
    st.session_state.daily_tip = random.choice(HYDRATION_TIPS)
# Reset this on each Streamlit rerun so repeated logo() calls cannot duplicate it.
st.session_state._logo_rendered_this_run = False

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');
:root { --navy:#103b70; --blue:#287fc9; --cyan:#36c2d4; --muted:#71869a; --pale:#eaf8fc; --line:#e1eef4; }
.stApp { background:linear-gradient(180deg,#eaf7fc 0%,#f8fcfe 62%,#eef8fc 100%); }
header[data-testid="stHeader"] { background:transparent; }
#MainMenu, footer { visibility:hidden; }
[data-testid="stMainBlockContainer"], .stMainBlockContainer, .block-container, section.main > div.block-container { box-sizing:border-box!important; width:min(100% - 32px, 520px)!important; max-width:520px!important; min-height:1500px!important; height:auto!important; overflow:visible!important; padding:24px 24px 100px!important; margin:18px auto!important; background:#fff!important; border:1px solid #e3f0f5; border-radius:34px; box-shadow:0 12px 42px #174c731c; }
html, body, [class*="css"] { font-family:'Nunito',Arial,sans-serif; }
h1,h2,h3 { color:var(--navy)!important; font-weight:900!important; letter-spacing:-.55px; }
h1 { font-size:27px!important; text-align:center; line-height:1.15!important; }
h2 { font-size:21px!important; } h3 {font-size:17px!important;}
p, .stCaption { color:var(--muted)!important; }
.stButton>button { width:100%; min-height:46px; border:0; border-radius:15px; color:#fff!important; font-weight:800; background:linear-gradient(110deg,#287fc9 0%,#299fce 55%,#36bfd2 100%); box-shadow:0 5px 14px #287fc922; transition:transform .18s ease,box-shadow .18s ease,filter .18s ease; }
.stButton>button p, .stButton>button span, .stButton>button div { color:#fff!important; }
.stButton>button:hover { background:linear-gradient(110deg,#1d70b5,#20a3c7); border:0; color:#fff!important; transform:translateY(-1px); box-shadow:0 8px 18px #287fc92b; }
.stButton>button:active { transform:translateY(0); }
[data-testid="stVerticalBlockBorderWrapper"] { border:1px solid var(--line)!important; border-radius:22px!important; background:linear-gradient(160deg,#fff 0%,#fcfeff 100%)!important; padding:16px; box-shadow:0 5px 18px #235f870b; }
div[data-testid="stProgressBar"]>div>div { background:linear-gradient(90deg,#287fc9,#36c2d4); border-radius:20px; }
div[data-testid="stProgressBar"] { background:#e8f2f6; border-radius:20px; padding:2px; }
div[data-testid="stImage"] { display:flex; justify-content:center; align-items:center; }
div[data-testid="stImage"] img { object-fit:contain; max-height:68px; filter:drop-shadow(0 3px 6px #0878cb1a); }
.stNumberInput input, .stSelectbox div[data-baseweb="select"] { border-radius:13px!important; border-color:#dcebf2!important; }
.brand { display:flex; align-items:center; justify-content:center; margin:0 auto 4px; }
.brand svg { width:76px;height:50px; }
.brand-name {font-size:24px;font-weight:900;color:var(--navy);letter-spacing:-.8px;line-height:1.05}
.brand-tag {text-align:center;color:var(--muted);font-size:12px;margin-bottom:14px}
.eyebrow {font-size:11px;font-weight:900;letter-spacing:1px;color:#287fc9}
.nav-label {font-size:10px;color:#71869a;text-align:center;margin-top:-8px}
div[class*="st-key-nav_"] button { min-height:48px; border:1px solid #e2eff4; border-radius:15px; background:#f8fcfd; color:#287fc9!important; box-shadow:none; font-size:13px; }
div[class*="st-key-nav_"] button p, div[class*="st-key-nav_"] button span { color:#287fc9!important; }
div[class*="st-key-nav_"] button:hover { background:#eaf7fb; color:#176bb5!important; border-color:#cfe8f1; box-shadow:none; }
hr { border-color:#e4eff4!important; }
@media(max-width:560px){[data-testid="stMainBlockContainer"],.stMainBlockContainer,.block-container,section.main > div.block-container{width:100%!important;max-width:100%!important;min-height:1500px!important;height:auto!important;overflow:visible!important;margin:0 auto!important;padding:18px 16px 100px!important;border-radius:0;box-shadow:none;border:0}.stApp{background:white}}
</style>
""", unsafe_allow_html=True)


def logo():
    if st.session_state.get("_logo_rendered_this_run", False):
        return
    st.session_state._logo_rendered_this_run = True

    logo_path = Path(__file__).parent / "assets" / "waterbuddy-logo.png"
    if logo_path.is_file():
        st.image(str(logo_path), width=120)
        return

    # Keep the app runnable when only app.py was copied to Codespaces.
    st.markdown("""<div class="brand"><svg viewBox="0 0 150 82" xmlns="http://www.w3.org/2000/svg" aria-label="WaterBuddy logo">
    <defs><linearGradient id="wb-fallback" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#65d7ec"/><stop offset=".55" stop-color="#168ed0"/><stop offset="1" stop-color="#05b7bd"/></linearGradient></defs>
    <path d="M5 12 Q26 4 34 18 L48 50 Q52 59 58 48 L72 16 Q81 -2 94 18 L108 49 Q113 59 119 47 L132 17 Q138 4 149 12 L135 59 Q129 79 113 77 Q101 76 94 61 L82 38 L70 62 Q62 78 48 77 Q34 77 27 59Z" fill="url(#wb-fallback)"/>
    <path d="M89 42 Q99 30 109 42 Q119 53 130 41" fill="none" stroke="#a9f4f2" stroke-width="5" stroke-linecap="round"/>
    <path d="M100 38q3-6 7 0m8 0q3-6 7 0" fill="none" stroke="#063b72" stroke-width="3" stroke-linecap="round"/>
    <path d="M99 47q9 9 18 0" fill="none" stroke="#063b72" stroke-width="3" stroke-linecap="round"/>
    </svg></div>""", unsafe_allow_html=True)


def header():
    a, b = st.columns([4, 1])
    with a:
        st.markdown('<div class="brand-name">WaterBuddy</div><div style="font-size:12px;color:#71869a">Stay Hydrated. Feel Great.</div>', unsafe_allow_html=True)
    with b:
        logo()
    st.markdown("<hr style='margin:14px 0 18px'>", unsafe_allow_html=True)


def mascot(size=205, mood="happy"):
    mouth = '<path d="M91 151 Q110 170 129 151"' if mood != "sleepy" else '<path d="M98 158 Q110 153 122 158"'
    face = (
        f'<div style="text-align:center;margin:14px auto"><svg width="{size}" height="{int(size*1.08)}" viewBox="0 0 220 238" xmlns="http://www.w3.org/2000/svg">'
        '<defs>'
        '<linearGradient id="drop" x1=".15" y1="0" x2=".85" y2="1"><stop stop-color="#9be9f7"/><stop offset=".45" stop-color="#4abbe8"/><stop offset="1" stop-color="#1680cb"/></linearGradient>'
        '<linearGradient id="shine" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".8"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '<radialGradient id="halo"><stop stop-color="#fff"/><stop offset="1" stop-color="#e7f7fb"/></radialGradient>'
        '</defs>'
        '<circle cx="110" cy="115" r="102" fill="url(#halo)"/>'
        '<circle cx="110" cy="115" r="86" fill="none" stroke="#d9f0f7" stroke-width="1.5"/>'
        '<circle cx="110" cy="115" r="72" fill="none" stroke="#e1f3f8" stroke-width="1.5"/>'
        '<ellipse cx="110" cy="212" rx="43" ry="7" fill="#a9ddeb" opacity=".35"/>'
        '<path d="M110 18C94 57 48 102 48 148a62 62 0 0 0 124 0c0-46-46-91-62-130Z" fill="url(#drop)"/>'
        '<path d="M51 151q-23-8-31-26m149 26q23-8 31-26M89 202l-8 19m50-19 8 19" fill="none" stroke="#0878cb" stroke-width="8" stroke-linecap="round"/>'
        '<path d="M91 71c8-17 15-28 19-35 4 14 5 24 3 34-2 10-8 17-15 16-8-1-11-7-7-15Z" fill="url(#shine)"/>'
        '<path d="M84 137q8-11 16 0m20 0q8-11 16 0" fill="none" stroke="#103b70" stroke-width="6" stroke-linecap="round"/>'
        '<circle cx="75" cy="153" r="6" fill="#f5a3b5" opacity=".55"/><circle cx="145" cy="153" r="6" fill="#f5a3b5" opacity=".55"/>'
        f'{mouth} fill="none" stroke="#103b70" stroke-width="5" stroke-linecap="round"/>'
        '<path d="M36 94l4 8m-12 5 8 1m148-14-4 8m12 5-8 1" fill="none" stroke="#49c3df" stroke-width="3" stroke-linecap="round"/>'
        '</svg></div>'
    )
    st.markdown(face, unsafe_allow_html=True)


def go(page):
    st.session_state.page = page
    st.rerun()


def add_water(amount):
    if amount > 0:
        st.session_state.water_intake += int(amount)
        st.toast(f"{int(amount):,} ml added 💧")


def navigation():
    st.markdown("<hr>", unsafe_allow_html=True)
    cols = st.columns(4)
    for col, icon, label, page in zip(cols, ["⌂", "+", "♧", "⚙"], ["Home", "Log", "Buddy", "Settings"], ["home", "log", "buddy", "settings"]):
        with col:
            if st.button(f"{icon}  {label}", key=f"nav_{page}"):
                go(page)


def progress():
    goal = max(1, st.session_state.daily_goal)
    return min(1.0, st.session_state.water_intake / goal)
def calculate_hydration(total_intake, daily_goal):
    """Return the values used by the progress display and milestone messages."""
    total = max(0, int(total_intake))
    goal = max(1, int(daily_goal))
    percentage = total / goal * 100
    return {
        "total": total,
        "goal": goal,
        "remaining": max(0, goal - total),
        "percentage": percentage,
        "progress": min(1.0, percentage / 100),
    }


def milestone_message(percentage):
    if percentage >= 100:
        return "Amazing! You reached your daily goal! 🎉"
    elif percentage >= 75:
        return "Great work! You reached 75%!"
    elif percentage >= 50:
        return "Great! You reached 50%!"
    elif percentage > 0:
        return "Every sip counts. Keep going!"
    return "Let’s get started!"


def mascot_mood(percentage):
    if percentage >= 100:
        return "excited"
    elif percentage >= 50:
        return "happy"
    return "sleepy"


page = st.session_state.page
if page == "welcome":
    logo()
    st.markdown('<div class="brand-name" style="text-align:center">WaterBuddy</div><div class="brand-tag">Stay Hydrated. Feel Great.</div>', unsafe_allow_html=True)
    mascot(230)
    st.markdown("<h1 style='font-size:32px!important'>Welcome to<br>WaterBuddy!</h1><p style='text-align:center;font-size:16px;line-height:1.55'>Your daily hydration companion for a healthier, happier you.</p>", unsafe_allow_html=True)
    st.write("")
    if st.button("Tap here to select your age group  →"):
        go("age")

elif page == "age":
    logo(); st.progress(.5); st.caption("STEP 1 OF 2")
    st.markdown("<h1>First, pick your age group.</h1><p style='text-align:center'>We’ll show a suggested daily intake for your group.</p>", unsafe_allow_html=True)
    for group, info in AGE_GROUPS.items():
        selected = st.session_state.age_group == group
        with st.container(border=True):
            left, right = st.columns([3, 2])
            left.markdown(f"**{('✓ ' if selected else '')}{group}**")
            left.caption(info["years"])
            right.markdown(f"**{info['range']}**")
            right.caption("Suggested target")
            if st.button("Selected ✓" if selected else f"Choose {group}", key=f"age_{group}"):
                st.session_state.age_group = group
                st.session_state.daily_goal = info["goal"]
                st.rerun()
    if st.button("Choose my water goal  →"):
        st.session_state.daily_goal = AGE_GROUPS[st.session_state.age_group]["goal"]
        go("goal")

elif page == "goal":
    header(); st.progress(1.0); st.caption("STEP 2 OF 2")
    st.markdown("<h1>Now pick your daily goal.</h1><p style='text-align:center'>Adjust the suggested target to suit your day.</p>", unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown('<div class="eyebrow" style="text-align:center">YOUR DAILY TARGET</div>', unsafe_allow_html=True)
        minus, value, plus = st.columns([1, 3, 1])
        if minus.button("−", key="goal_minus"):
            st.session_state.daily_goal = max(250, st.session_state.daily_goal - 250); st.rerun()
        value.markdown(f"<h1 style='font-size:36px!important'>{st.session_state.daily_goal:,}</h1><p style='text-align:center'>ml per day</p>", unsafe_allow_html=True)
        if plus.button("+", key="goal_plus"):
            st.session_state.daily_goal = min(5000, st.session_state.daily_goal + 250); st.rerun()
        st.info(f"Suggested for {st.session_state.age_group}: {AGE_GROUPS[st.session_state.age_group]['range']}")
    st.caption("You can update your goal anytime in Settings.")
    if st.button("Start my journey  →"):
        st.session_state.water_intake = 0; go("home")

elif page == "home":
    header()
    hour = dt.datetime.now().hour
    greeting = "Good morning!" if hour < 12 else "Good afternoon!" if hour < 17 else "Good evening!"
    st.markdown(f"<h2>{greeting}</h2>", unsafe_allow_html=True)
    st.caption("Here’s how your hydration is looking today!")
    pct = int(progress()*100); remaining = max(0, st.session_state.daily_goal-st.session_state.water_intake)
    message = "Goal complete! 🎉" if pct >= 100 else "Halfway there!" if pct >= 50 else "Keep going!" if pct else "Let’s get started!"
    hydration = calculate_hydration(st.session_state.water_intake, st.session_state.daily_goal)
    pct = int(hydration["percentage"])
    message = milestone_message(pct)
    with st.container(border=True):
        st.markdown('<div class="eyebrow">TODAY’S PROGRESS</div>', unsafe_allow_html=True)
        st.markdown(f"<h2>{message}</h2><p>You and your buddy are doing brilliantly.</p><h1 style='text-align:left'>{st.session_state.water_intake:,} <span style='font-size:15px;color:#71869a'>/ {st.session_state.daily_goal:,} ml</span></h1>", unsafe_allow_html=True)
        st.progress(progress()); l, r = st.columns(2); l.caption(f"{pct}% complete"); r.caption(f"{remaining:,} ml to go")
        st.markdown(f"<h2>{message}</h2><p>You and your buddy are doing brilliantly.</p><h1 style='text-align:left'>{hydration['total']:,} <span style='font-size:15px;color:#71869a'>/ {hydration['goal']:,} ml</span></h1>", unsafe_allow_html=True)
        st.progress(hydration["progress"]); l, r = st.columns(2); l.caption(f"{pct}% complete"); r.caption(f"{hydration['remaining']:,} ml to go")
        if st.button("＋  Log water", key="home_log"): go("log")
    with st.container(border=True):
        st.markdown("**Your WaterBuddy**"); mascot(160, "happy" if pct else "sleepy")
        st.markdown("**Your WaterBuddy**"); mascot(160, mascot_mood(pct))
        st.markdown(f"<h3 style='text-align:center'>{message}</h3><p style='text-align:center'>Keep logging water to see your buddy’s progress!</p>", unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown("<div class='eyebrow'>QUICK ADD</div><h3>What did you drink?</h3>", unsafe_allow_html=True)
        if st.button("＋  Add one glass · 250 ml", key="quick_add"):
            add_water(250); st.rerun()
    st.info(f"💡 WaterBuddy tip: {st.session_state.daily_tip}")
    navigation()

elif page == "log":
    header()
    st.markdown("<h1>How much did you drink?</h1><p style='text-align:center'>Choose a common amount or enter your own.</p>", unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown("<div style='text-align:center;background:linear-gradient(120deg,#287fc9,#36c2d4);color:white;border-radius:18px;padding:22px 10px'><div style='font-size:27px'>＋</div><div style='font-size:28px;font-weight:900'>250 ml</div><div style='font-size:12px'>One standard glass</div></div>", unsafe_allow_html=True)
        if st.button("Add 250 ml", key="add_250"): add_water(250); st.rerun()
        st.markdown("**Other amounts**")
        for row in ([150, 330], [500, 750]):
            cols = st.columns(2)
            for col, amount in zip(cols, row):
                if col.button(f"{amount} ml", key=f"log_{amount}"): add_water(amount); st.rerun()
        st.markdown("---")
        custom = st.number_input("Custom amount (ml)", min_value=1, max_value=5000, value=400, step=50)
        if st.button("Add to today", key="custom_add"): add_water(custom); st.rerun()
    st.info(f"Today’s intake: {st.session_state.water_intake:,} ml")
    navigation()

elif page == "buddy":
    header(); st.markdown("<h2 style='text-align:center'>Your water buddy</h2><p style='text-align:center'>Your buddy gets happier as you work towards your goal.</p>", unsafe_allow_html=True)
    pct = int(progress()*100); mood = "excited" if pct >= 100 else "happy" if pct >= 50 else "sleepy"
    text = "Celebrating!" if pct >= 100 else "Energised!" if pct >= 75 else "Feeling refreshed!" if pct >= 50 else "Let’s get started!"
    hydration = calculate_hydration(st.session_state.water_intake, st.session_state.daily_goal)
    pct = int(hydration["percentage"])
    mood = mascot_mood(pct)
    text = milestone_message(pct)
    with st.container(border=True):
        st.markdown('<div class="eyebrow" style="text-align:center">YOUR WATERBUDDY</div>', unsafe_allow_html=True); mascot(220, mood)
        st.markdown(f"<h2 style='text-align:center'>{text}</h2><p style='text-align:center'>You’ve completed {pct}% of your daily goal!</p>", unsafe_allow_html=True); st.progress(progress())
        st.markdown(f"<h2 style='text-align:center'>{text}</h2><p style='text-align:center'>You’ve completed {pct}% of your daily goal!</p>", unsafe_allow_html=True); st.progress(hydration["progress"])
    st.markdown("**YOUR DAILY MILESTONES**")
    for target, label in [(50,"Refreshed"),(75,"Energised"),(100,"Celebrating")]:
        with st.container(border=True): st.markdown(f"{'✅' if pct >= target else '💧'}  **{target}% — {label}**"); st.caption("Milestone reached!" if pct >= target else "Keep going to reach this milestone.")
    if st.button("Log more water  →"): go("log")
    navigation()

elif page == "settings":
    header(); st.markdown("<h1>Settings</h1>", unsafe_allow_html=True); st.caption("Make WaterBuddy work just the way you like.")
    with st.container(border=True):
        st.markdown("**💧 Age group**"); st.caption("Your selected age group")
        selected = st.selectbox("Change age group", list(AGE_GROUPS), index=list(AGE_GROUPS).index(st.session_state.age_group))
        if st.button("Update age group"):
            st.session_state.age_group = selected; st.session_state.daily_goal = AGE_GROUPS[selected]["goal"]; st.rerun()
    with st.container(border=True):
        st.markdown("**＋ Daily water goal**"); st.caption("Adjust your target in 250 ml steps.")
        minus, value, plus = st.columns([1,3,1])
        if minus.button("−", key="settings_minus"): st.session_state.daily_goal=max(250,st.session_state.daily_goal-250); st.rerun()
        value.markdown(f"<h2 style='text-align:center'>{st.session_state.daily_goal:,} ml</h2>", unsafe_allow_html=True)
        if plus.button("+", key="settings_plus"): st.session_state.daily_goal=min(5000,st.session_state.daily_goal+250); st.rerun()
    with st.container(border=True):
        st.markdown("**↻ Ready for a fresh start?**"); st.caption("Clear today’s water log. Your age group and goal stay the same.")
        if st.button("Start new day", key="new_day"):
            st.session_state.water_intake=0; st.session_state.last_date=dt.date.today().isoformat(); st.toast("A fresh day has started!"); st.rerun()
            st.session_state.water_intake=0; st.session_state.last_date=dt.date.today().isoformat(); st.session_state.daily_tip=random.choice(HYDRATION_TIPS); st.toast("A fresh day has started!"); st.rerun()
    navigation()
