import streamlit as st
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
from zoneinfo import ZoneInfo
import re
from pathlib import Path

st.set_page_config(
    page_title="Gowtham Model Schools-ALEAP | Admission Enquiry",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ------------------------- SCHOOL CONFIGURATION -------------------------
SCHOOL_NAME = "Gowtham Model Schools"
BRANCHES = ["ALEAP"]  # Add other approved branches here when required.
CLASSES = [
    "Nursery", "LKG", "UKG",
    "Class I", "Class II", "Class III", "Class IV", "Class V",
    "Class VI", "Class VII", "Class VIII", "Class IX", "Class X"
]
SHEET_TAB_NAME = "Admission Leads"
LOGO_PATH = Path(__file__).parent / "assets" / "gms_logo.webp"
# ------------------------------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
:root {
  --gms-purple:#55216f; --gms-deep:#351047; --gms-pink:#e33d83;
  --gms-gold:#f4bd55; --ink:#242033; --muted:#6d6878;
}
html { scroll-behavior:smooth; }
.stApp { background:#fbf9fc; color:var(--ink); font-family:'DM Sans',sans-serif; }
.block-container { max-width:1120px; padding-top:1.15rem; padding-bottom:3rem; }
#MainMenu, footer { visibility:hidden; }
header[data-testid="stHeader"] { background:transparent; }
div[data-testid="stToolbar"] { visibility:hidden; height:0; }
.topbar { display:flex; justify-content:space-between; align-items:center; gap:16px;
  background:#fff; border:1px solid #eee5f2; border-radius:14px; padding:13px 19px;
  box-shadow:0 6px 22px rgba(53,16,71,.05); margin-bottom:18px; }
.brand { color:var(--gms-deep); font:800 18px Manrope,sans-serif; letter-spacing:-.5px; }
.brand small { display:block; color:#8a8290; font:600 10px 'DM Sans',sans-serif; letter-spacing:1.5px; margin-top:2px; }
.top-label { color:var(--gms-purple); font-size:12px; font-weight:800; letter-spacing:1px; text-transform:uppercase; }
.hero { background:linear-gradient(115deg,#351047 0%,#55216f 56%,#87336f 100%);
  border-radius:22px; padding:39px 40px; color:#fff; position:relative; overflow:hidden; }
.hero:after { content:""; position:absolute; width:310px; height:310px; right:-75px; top:-115px;
  border:1px solid rgba(255,255,255,.17); border-radius:50%;
  box-shadow:0 0 0 28px rgba(255,255,255,.035),0 0 0 58px rgba(255,255,255,.025); }
.hero-kicker { color:#ffd889; font-weight:800; font-size:11px; letter-spacing:2px; }
.hero h1 { color:#fff; font:800 clamp(30px,4vw,47px)/1.12 Manrope,sans-serif; letter-spacing:-1.4px; margin:13px 0 12px; max-width:700px; }
.hero p { color:#f1e7f5; font-size:15px; line-height:1.7; max-width:640px; margin-bottom:0; }
.hero-tag { display:inline-block; border:1px solid rgba(255,255,255,.25); border-radius:99px;
  padding:7px 11px; color:#fff; font-size:11px; margin:18px 6px 0 0; }
.section-title { font:800 25px Manrope,sans-serif; color:var(--gms-deep); margin:0 0 6px; }
.section-sub { color:var(--muted); font-size:14px; line-height:1.6; margin-bottom:18px; }
.form-shell { background:#fff; border:1px solid #eee5f2; border-radius:19px; padding:25px;
  box-shadow:0 12px 34px rgba(53,16,71,.07); }
.form-head { background:#fbf5fc; border-left:4px solid var(--gms-pink); padding:12px 15px;
  border-radius:8px; color:#5b4566; font-size:13px; line-height:1.55; margin-bottom:20px; }
.benefit { background:#fff; border:1px solid #eee5f2; border-radius:14px; padding:17px; margin-bottom:12px; }
.benefit b { display:block; color:var(--gms-deep); font:700 15px Manrope,sans-serif; margin-bottom:5px; }
.benefit span { color:#766f7d; font-size:13px; line-height:1.55; }
.footer { background:#281035; color:#eee4f3; padding:22px 25px; border-radius:16px; margin-top:32px; }
.footer strong { color:#fff; font:800 17px Manrope,sans-serif; }
.footer small { color:#cbbbd3; line-height:1.7; }
div[data-testid="stForm"] { border:0; padding:0; background:transparent; }
div.stButton > button, div[data-testid="stFormSubmitButton"] button {
  background:var(--gms-pink); color:white; border:0; border-radius:9px; min-height:46px;
  font-weight:800; width:100%;
}
div.stButton > button:hover, div[data-testid="stFormSubmitButton"] button:hover {
  background:#c82e70; color:white; border:0;
}
label { color:#3b3043 !important; font-weight:700 !important; }
input, textarea { border-radius:8px !important; }
@media(max-width:700px) {
 .hero { padding:29px 23px; }
 .topbar { align-items:flex-start; flex-direction:column; }
 .form-shell { padding:18px; }
}
</style>
""", unsafe_allow_html=True)

logo_col, title_col = st.columns([0.22, 0.78], vertical_alignment="center")
with logo_col:
    if LOGO_PATH.exists():
        st.image(str(LOGO_PATH), width=112)
with title_col:
    st.markdown("""
    <div style="text-align:right; color:#55216f; font-size:12px; font-weight:800; letter-spacing:1px; text-transform:uppercase;">
      Admissions Enquiry
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="hero-kicker">ADMISSIONS ENQUIRY</div>
  <h1>Give your child a confident start to a brighter future.</h1>
  <p>Share your details with Gowtham Model Schools. Our admissions team can contact you to discuss the admission enquiry and next steps.</p>
  <span class="hero-tag">🎓 Enquiry for 2026–27</span>
  <span class="hero-tag">📍 ALEAP Branch</span>
</div>
""", unsafe_allow_html=True)

st.write("")
left, right = st.columns([0.9, 1.1], gap="large")

with left:
    st.markdown("""
    <div style="padding:10px 2px 0">
      <div class="section-title">A learning journey starts here.</div>
      <div class="section-sub">Submit the admission enquiry form and share a few details. The school team can follow up with you.</div>
      <div class="benefit"><b>📘 Learning-focused environment</b><span>Explore the learning opportunities available at Gowtham Model Schools.</span></div>
      <div class="benefit"><b>🤝 Parent partnership</b><span>Our enquiry process helps the admissions team understand your requirements.</span></div>
      <div class="benefit"><b>📞 Personal follow-up</b><span>Provide an active phone number so the school can get in touch.</span></div>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("What happens after I submit the enquiry?"):
        st.write("Your enquiry is recorded in the connected Google Sheet. The admissions team can review the lead and contact you using the details provided.")

with right:
    # Use a real Streamlit container. Opening an HTML div in one st.markdown()
    # call and closing it in another creates a detached, empty white box.
    with st.container(border=True):
        st.markdown('<div class="section-title">Admission Enquiry Form</div>', unsafe_allow_html=True)
        st.markdown('<div class="form-head">Please complete the fields below. Fields marked * are required. Your information will be used by the school for admission enquiry follow-up.</div>', unsafe_allow_html=True)

        with st.form("gms_admission_enquiry", clear_on_submit=True):
            parent_name = st.text_input("Parent Name *", placeholder="Enter parent / guardian name")
            phone = st.text_input("Phone Number *", placeholder="10-digit mobile number", max_chars=15)
            email = st.text_input("Email ID", placeholder="name@example.com")
            branch = st.selectbox("Branch *", options=BRANCHES, index=0)
            admission_class = st.selectbox("Admission for (Classes) *", options=CLASSES, index=0)
            comment = st.text_area("Comment", placeholder="Any question or details you would like to share...", height=100)
            consent = st.checkbox("I agree that the school may contact me regarding this admission enquiry.")
            submitted = st.form_submit_button("Submit Admission Enquiry")

    if submitted:
        errors = []
        if not parent_name.strip():
            errors.append("Please enter Parent Name.")
        digits = re.sub(r"\D", "", phone)
        if len(digits) != 10:
            errors.append("Please enter a valid 10-digit Indian phone number.")
        if email.strip() and not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email.strip()):
            errors.append("Please enter a valid Email ID.")
        if not consent:
            errors.append("Please provide consent for the school to contact you.")

        if errors:
            for err in errors:
                st.error(err)
        else:
            try:
                if "gcp_service_account" not in st.secrets:
                    raise RuntimeError("Google Sheets is not configured yet. Follow SETUP_GOOGLE_SHEETS.md.")
                credentials = Credentials.from_service_account_info(
                    dict(st.secrets["gcp_service_account"]),
                    scopes=[
                        "https://www.googleapis.com/auth/spreadsheets",
                        "https://www.googleapis.com/auth/drive",
                    ],
                )
                client = gspread.authorize(credentials)
                spreadsheet_id = st.secrets["google_sheets"]["spreadsheet_id"]
                spreadsheet = client.open_by_key(spreadsheet_id)

                try:
                    worksheet = spreadsheet.worksheet(SHEET_TAB_NAME)
                except gspread.WorksheetNotFound:
                    worksheet = spreadsheet.add_worksheet(title=SHEET_TAB_NAME, rows=1000, cols=8)
                    worksheet.append_row([
                        "Submitted At", "Parent Name", "Phone Number", "Email ID",
                        "Branch", "Admission for (Class)", "Comment", "Consent"
                    ])

                # Add headers if this is an existing empty tab.
                if not worksheet.row_values(1):
                    worksheet.append_row([
                        "Submitted At", "Parent Name", "Phone Number", "Email ID",
                        "Branch", "Admission for (Class)", "Comment", "Consent"
                    ])

                submitted_at = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%Y-%m-%d %H:%M:%S")
                worksheet.append_row([
                    submitted_at, parent_name.strip(), digits, email.strip(),
                    branch, admission_class, comment.strip(), "Yes"
                ], value_input_option="USER_ENTERED")
                st.success("Thank you! Your admission enquiry has been submitted successfully.")
                st.info("The admissions team can now review your enquiry in the Google Sheet.")
            except Exception as exc:
                st.error("We couldn't save your enquiry to Google Sheets. Please try again or contact the school office.")
                st.caption(f"Technical detail: {str(exc)}")


st.markdown("""
<div class="footer">
  <strong>Gowtham Model Schools</strong><br>
  <small>Admission Enquiry • ALEAP Branch<br>
  This is a standalone admission enquiry landing page. For official admission details, please contact the school directly.</small>
</div>
""", unsafe_allow_html=True)

st.caption("Privacy note: Enquiry details are sent to the school's configured Google Sheet. Restrict spreadsheet access to authorised admissions staff.")
