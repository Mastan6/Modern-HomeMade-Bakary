import streamlit as st
from pathlib import Path
from urllib.parse import quote

# ------------------------------------------------------------
# Modern Homemade Bakers | Streamlit landing page
# Update the business details below before deploying.
# ------------------------------------------------------------
st.set_page_config(
    page_title="Modern Homemade Bakers | Custom Cakes in Hyderabad",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
IMG = ROOT / "images"

BUSINESS_NAME = "Modern Homemade Bakers"
LOCATION = "Hyderabad, Telangana"
WHATSAPP_NUMBER = "91XXXXXXXXXX"  # Replace with your WhatsApp number, country code included
PHONE_DISPLAY = "+91 XXXXX XXXXX"  # Replace with your contact number
INSTAGRAM_URL = "https://www.instagram.com/"  # Replace with your Instagram profile URL
ORDER_MESSAGE = "Hi Modern Homemade Bakers! I would like to enquire about a customised cake."

def img(name):
    path = IMG / name
    return str(path) if path.exists() else None

wa_url = f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(ORDER_MESSAGE)}"

# Small CSS layer for a warm, premium bakery look
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700;800&display=swap');
:root { --ink:#382723; --muted:#79645e; --rose:#b85f58; --cream:#fff8f2; --line:#f0ded5; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; color:var(--ink); }
.stApp { background:linear-gradient(180deg,#fffaf6 0%,#fff 48%,#fff8f2 100%); }
.block-container { max-width:1180px; padding-top:1.2rem; padding-bottom:3rem; }
h1,h2,h3 { font-family:'Playfair Display',serif !important; color:var(--ink); }
h1 { font-size:clamp(2.6rem,5vw,4.6rem) !important; line-height:1.05 !important; }
h2 { font-size:2.25rem !important; }
p { color:var(--muted); line-height:1.7; }
div.stButton > button, div.stLinkButton > a {
  background:#a94f4b; color:white; border:0; border-radius:999px;
  padding:.72rem 1.35rem; font-weight:700; min-height:2.8rem;
}
div.stButton > button:hover, div.stLinkButton > a:hover { background:#873d3a; color:white; border:0; }
.hero-tag { display:inline-block; padding:7px 14px; border-radius:30px; background:#f8e8df; color:#99524c; font-size:.82rem; font-weight:700; letter-spacing:.04em; }
.small-label { color:#a65a54; font-weight:700; letter-spacing:.12em; text-transform:uppercase; font-size:.76rem; }
.feature-card { background:white; border:1px solid var(--line); border-radius:18px; padding:22px; height:100%; box-shadow:0 8px 28px rgba(80,40,30,.04); }
.product-card { background:white; border:1px solid var(--line); border-radius:18px; overflow:hidden; height:100%; }
.product-copy { padding:18px 20px 20px; }
.price-note { color:#a6534d; font-size:.85rem; font-weight:700; }
.soft-panel { background:#fff0e9; border:1px solid #f3d9ce; border-radius:22px; padding:28px; }
hr { border-color:#f0ded5; }
footer { visibility:hidden; }
#MainMenu {visibility:hidden;} header {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# Header
head1, head2 = st.columns([1.4, 1], vertical_alignment="center")
with head1:
    st.markdown(f"### 🎂 {BUSINESS_NAME}")
with head2:
    st.markdown(
        f"<div style='text-align:right;color:#8a6e66;font-size:.9rem'>📍 {LOCATION} &nbsp; • &nbsp; Made fresh for you</div>",
        unsafe_allow_html=True
    )
st.divider()

# Hero
left, right = st.columns([1.05, 1], gap="large", vertical_alignment="center")
with left:
    st.markdown('<span class="hero-tag">HOMEMADE • FRESH • MADE WITH LOVE</span>', unsafe_allow_html=True)
    st.title("Every celebration deserves a beautiful cake.")
    st.markdown(
        "From birthdays to your most special milestones, enjoy freshly prepared "
        "custom cakes made with care, flavour and a personal touch."
    )
    st.markdown("**No preservatives. Freshly prepared. Customised just for you.**")
    cta1, cta2 = st.columns([1,1])
    with cta1:
        st.link_button("💬 Order on WhatsApp", wa_url, use_container_width=True)
    with cta2:
        st.link_button("📷 Follow on Instagram", INSTAGRAM_URL, use_container_width=True)
    st.caption("Taking orders in Hyderabad • Please place orders in advance.")
with right:
    if img("hero_cake.jpg"):
        st.image(img("hero_cake.jpg"), use_container_width=True)

st.write("")
st.markdown("<div class='small-label'>WHY CHOOSE US</div>", unsafe_allow_html=True)
st.header("A little homemade love in every bite")
features = st.columns(3)
feature_data = [
    ("🥣", "Fresh ingredients", "Prepared with care using quality ingredients for a delicious, memorable treat."),
    ("✨", "Made to your style", "Choose your flavour, colours, theme and finish. We make your cake feel personal."),
    ("🏡", "Homemade goodness", "Small-batch homemade baking with attention to freshness, hygiene and detail."),
]
for col, (emoji, title, body) in zip(features, feature_data):
    with col:
        st.markdown(f"<div class='feature-card'><div style='font-size:2rem'>{emoji}</div><h3 style='font-size:1.35rem'>{title}</h3><p>{body}</p></div>", unsafe_allow_html=True)

st.write("")
st.markdown("<div class='small-label'>OUR CAKE COLLECTION</div>", unsafe_allow_html=True)
st.header("Find the cake for your occasion")
st.write("A few favourites to inspire your next celebration. Every design can be customised.")
products = [
    ("chocolate_cake.jpg", "Chocolate Cakes", "Rich chocolate flavour for the true chocolate lover."),
    ("birthday_cake.jpg", "Birthday Cakes", "Personalised designs to make their day extra special."),
    ("custom_cake.jpg", "Custom Theme Cakes", "Your theme, colours and ideas brought to life."),
]
cols = st.columns(3, gap="medium")
for col, (photo, title, desc) in zip(cols, products):
    with col:
        st.markdown("<div class='product-card'>", unsafe_allow_html=True)
        if img(photo):
            st.image(img(photo), use_container_width=True)
        st.markdown(f"<div class='product-copy'><h3 style='font-size:1.35rem'>{title}</h3><p>{desc}</p><span class='price-note'>Ask us for a quote →</span></div></div>", unsafe_allow_html=True)

st.write("")
st.markdown("<div class='small-label'>HOW TO ORDER</div>", unsafe_allow_html=True)
st.header("Your cake, made simple")
steps = st.columns(3)
for col, number, title, body in zip(
    steps,
    ["01", "02", "03"],
    ["Share your idea", "Confirm the details", "Enjoy your cake"],
    ["Message us with the occasion, date, servings and inspiration photo.",
     "We'll discuss flavour, design, availability and pricing with you.",
     "Collect your freshly prepared cake and make the moment sweeter."]
):
    with col:
        st.markdown(f"<div class='feature-card'><div class='small-label'>{number}</div><h3 style='font-size:1.3rem'>{title}</h3><p>{body}</p></div>", unsafe_allow_html=True)

st.write("")
left, right = st.columns([1.15, .85], gap="large", vertical_alignment="center")
with left:
    st.markdown("<div class='soft-panel'>", unsafe_allow_html=True)
    st.markdown("<div class='small-label'>LET'S MAKE SOMETHING DELICIOUS</div>", unsafe_allow_html=True)
    st.header("Have a celebration coming up?")
    st.write("Tell us what you're celebrating. We'll help you choose a flavour and design that feels just right.")
    st.link_button("💬 Chat with us on WhatsApp", wa_url)
    st.markdown("</div>", unsafe_allow_html=True)
with right:
    st.subheader("Quick enquiry")
    with st.form("cake_enquiry"):
        name = st.text_input("Your name")
        occasion = st.selectbox("What are you celebrating?", ["Birthday", "Anniversary", "Wedding / Engagement", "Baby shower", "Other"])
        date = st.text_input("Event date (e.g. 25 December)")
        servings = st.selectbox("Approximate servings", ["5–8", "10–15", "20–25", "30+", "Not sure yet"])
        notes = st.text_area("Cake flavour / design idea (optional)")
        submitted = st.form_submit_button("Prepare WhatsApp enquiry", use_container_width=True)
    if submitted:
        details = f"Hi! I'm {name or 'a customer'}. Occasion: {occasion}. Event date: {date or 'Not decided'}. Servings: {servings}. Details: {notes or 'Please suggest options.'}"
        link = f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(details)}"
        st.success("Your enquiry is ready. Tap below to send it on WhatsApp.")
        st.link_button("Send enquiry on WhatsApp", link, use_container_width=True)

st.divider()
f1, f2 = st.columns([1.2,1], vertical_alignment="center")
with f1:
    st.markdown(f"**{BUSINESS_NAME}**  \nFreshness • Hygiene • Homemade Love  \n📍 {LOCATION}")
with f2:
    st.markdown(f"<div style='text-align:right;color:#8a6e66'>Contact: {PHONE_DISPLAY}<br/>Custom cakes made with love ❤️</div>", unsafe_allow_html=True)
st.caption("© 2026 Modern Homemade Bakers. All rights reserved. Cake images in this starter project are illustrative; replace them with your own product photographs.")
