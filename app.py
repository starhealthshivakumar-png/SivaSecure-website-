from pathlib import Path
from urllib.parse import quote
import streamlit as st

def whatsapp_link(message):
    phone = "919030669849"
    encoded_message = quote(message)
    return f"https://wa.me/{phone}?text={encoded_message}"
# ==========================================================
# SIVASECURE | INSURANCE & INVESTMENT SERVICES
# Premium, responsive Streamlit business landing page
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"

st.set_page_config(
    page_title="SivaSecure | Insurance & Investment Services",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

NAVY = "#08285F"
BLUE = "#0B5BA8"
GOLD = "#DDB13A"
PALE = "#F4F7FC"
TEXT = "#24344D"



def image_path(filename: str) -> str:
    """Find images in either the images folder or repository root."""
    possible_paths = [
        IMAGE_DIR / filename,
        BASE_DIR / filename,
        IMAGE_DIR / "images" / filename,
    ]

    for path in possible_paths:
        if path.exists():
            return str(path)

    st.error(f"Required image not found: {filename}")
    st.stop()


# -------------------- DESIGN SYSTEM --------------------

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: Inter, Arial, sans-serif;
    }}

    .stApp {{
        background: {PALE};
    }}

    .block-container {{
        max-width: 1260px;
        padding-top: 1rem;
        padding-bottom: 3rem;
    }}

    .top-strip {{
        background: {NAVY};
        color: #fff;
        text-align: center;
        padding: 10px 14px;
        border-radius: 12px;
        font-size: 14px;
        font-weight: 600;
        margin: 10px 0 20px;
    }}

    .section-heading {{
        color: {NAVY};
        font-size: clamp(25px, 3vw, 34px);
        font-weight: 800;
        margin: 16px 0 5px;
    }}

    .section-description {{
        color: #5B6B80;
        font-size: 15px;
        margin-bottom: 20px;
    }}

    .service-card {{
        background: #fff;
        border: 1px solid #E1E8F1;
        border-radius: 18px;
        padding: 17px;
        min-height: 150px;
        box-shadow: 0 8px 22px rgba(8,40,95,.06);
    }}

    .service-card h3 {{
        color: {NAVY};
        font-size: 21px;
        margin: 0 0 8px;
    }}

    .service-card p {{
        color: #4B5B70;
        font-size: 14px;
        line-height: 1.55;
        margin: 0;
    }}

    .about-panel {{
        background: #fff;
        border: 1px solid #E1E8F1;
        border-radius: 20px;
        padding: 25px;
        box-shadow: 0 8px 24px rgba(8,40,95,.05);
    }}

    .gold-panel {{
        background: linear-gradient(110deg, #FFF8E6, #FFFFFF);
        border: 1px solid #E8CD83;
        border-left: 7px solid {GOLD};
        border-radius: 18px;
        padding: 22px;
    }}

    .advisor-panel {{
        background: linear-gradient(135deg, #FFFFFF, #EEF4FC);
        border: 1px solid #DCE5F0;
        border-radius: 20px;
        padding: 24px;
    }}

    .feature-pill {{
        display: inline-block;
        background: #EAF1FB;
        color: {NAVY};
        border: 1px solid #D4E0F0;
        padding: 8px 12px;
        border-radius: 30px;
        margin: 4px 5px 4px 0;
        font-size: 13px;
        font-weight: 700;
    }}

    .footer {{
        background: {NAVY};
        color: white;
        padding: 30px 20px;
        border-radius: 20px;
        text-align: center;
    }}

    .muted-note {{
        color: #68788E;
        font-size: 12px;
        line-height: 1.5;
    }}

    div.stButton > button, div.stLinkButton > a {{
        border-radius: 10px;
        font-weight: 700;
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# -------------------- HEADER / BRAND --------------------

logo_col, brand_col, contact_col = st.columns(
    [1.0, 2.6, 1.5],
    vertical_alignment="center",
)

with logo_col:
    st.image(
        image_path("sivasecure_logo_original.webp"),
        use_container_width=True,
    )

with brand_col:
    st.markdown(
        f"""
        <div style="font-size:30px;font-weight:800;color:{NAVY};">
            SivaSecure
        </div>
        <div style="font-size:16px;font-weight:700;color:#43546B;">
            Insurance &amp; Investment Services
        </div>
        <div style="font-size:13px;color:#68788E;margin-top:5px;">
            Six essential financial solutions under one roof
        </div>
        """,
        unsafe_allow_html=True,
    )

with contact_col:
    st.link_button(
        "💬 WhatsApp Us",
        whatsapp_link("Hello SivaSecure, I would like to know more about your services."),
        type="primary",
        use_container_width=True,
    )
    st.caption("Call / WhatsApp: 9030669849")

st.markdown(
    '<div class="top-strip">PROTECT YOUR FAMILY • PLAN YOUR FUTURE • CONNECT WITH SIVASECURE</div>',
    unsafe_allow_html=True,
)


# -------------------- HERO BANNER --------------------

st.image(
    image_path("sivasecure_hero_banner.webp"),
    use_container_width=True,
)

st.markdown("")
hero_btn1, hero_btn2, hero_spacer = st.columns([1.2, 1.2, 3])
with hero_btn1:
    st.link_button(
        "Explore Our Services",
        "#our-services",
        use_container_width=True,
    )
with hero_btn2:
    st.link_button(
        "Talk to an Advisor",
        whatsapp_link("Hello Shivakumar, I would like to discuss my insurance and investment requirements."),
        use_container_width=True,
    )


# -------------------- ABOUT SIVASECURE --------------------

st.markdown(
    '<div class="section-heading">About SivaSecure</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="section-description">A single place to explore important insurance and investment solutions.</div>',
    unsafe_allow_html=True,
)

about_left, about_right = st.columns([1.55, 1], gap="large", vertical_alignment="center")

with about_left:
    st.markdown(
        f"""
        <div class="about-panel">
            <h2 style="color:{NAVY};margin-top:0;">Your Protection. Your Family. Your Financial Future.</h2>
            <p style="color:{TEXT};line-height:1.8;">
                <b>SivaSecure – Insurance &amp; Investment Services</b> brings together
                six important financial service categories under one roof:
                Health Insurance, Life Insurance, Motor Insurance, Mutual Funds,
                Child Plans and Retirement Plans.
            </p>
            <p style="color:{TEXT};line-height:1.8;">
                Our aim is to help individuals and families understand the available
                options and connect with suitable solutions based on their needs,
                priorities and eligibility.
            </p>
            <p style="color:{TEXT};line-height:1.8;margin-bottom:0;">
                Connect with SivaSecure for a conversation about protecting what
                matters today and planning for tomorrow.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with about_right:
    if (IMAGE_DIR / "six_services_overview.webp").exists():
        st.image(
            image_path("six_services_overview.webp"),
            use_container_width=True,
        )
    else:
        st.image(
            image_path("health_insurance.webp"),
            use_container_width=True,
        )


# -------------------- SIX SERVICES --------------------

st.markdown(
    '<div id="our-services" class="section-heading">Our Six Special Services</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="section-description">Explore each service and contact us for more information.</div>',
    unsafe_allow_html=True,
)

services = [
    {
        "image": "health_insurance.webp",
        "title": "Health Insurance",
        "brief": "Explore health cover options that may help with eligible hospitalisation and medical expenses. Review coverage, waiting periods, exclusions and policy terms.",
        "message": "Hello SivaSecure, I am interested in Health Insurance. Please share more details.",
    },
    {
        "image": "life_insurance.webp",
        "title": "Life Insurance",
        "brief": "Understand life cover options designed to provide financial support to your loved ones, based on your family needs and chosen policy.",
        "message": "Hello SivaSecure, I am interested in Life Insurance. Please share more details.",
    },
    {
        "image": "motor_insurance.webp",
        "title": "Motor Insurance",
        "brief": "Explore insurance options for your car and two-wheeler, including applicable third-party and own-damage cover, subject to policy terms.",
        "message": "Hello SivaSecure, I am interested in Motor Insurance. Please share more details.",
    },
    {
        "image": "mutual_funds.webp",
        "title": "Mutual Funds",
        "brief": "Learn about mutual fund categories, investment horizons and risk levels so you can understand options before making an investment decision.",
        "message": "Hello SivaSecure, I would like to know more about Mutual Funds.",
    },
    {
        "image": "child_plans.webp",
        "title": "Child Plans",
        "brief": "Plan towards future education and important milestones with suitable insurance or investment options, depending on your goals and needs.",
        "message": "Hello SivaSecure, I am interested in Child Plans. Please share more details.",
    },
    {
        "image": "retirement_plans.webp",
        "title": "Retirement Plans",
        "brief": "Explore ways to prepare for long-term financial needs and work towards your retirement goals with suitable planning options.",
        "message": "Hello SivaSecure, I am interested in Retirement Plans. Please share more details.",
    },
]

for start in (0, 3):
    cols = st.columns(3, gap="large")
    for col, service in zip(cols, services[start:start + 3]):
        with col:
            st.image(
                image_path(service["image"]),
                use_container_width=True,
            )
            st.markdown(
                f"""
                <div class="service-card">
                    <h3>{service["title"]}</h3>
                    <p>{service["brief"]}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.link_button(
                "Enquire on WhatsApp",
                whatsapp_link(service["message"]),
                use_container_width=True,
            )


# -------------------- HEALTH INSURANCE EMI --------------------

st.markdown(
    '<div class="section-heading">Health Insurance EMI Facility</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="gold-panel">
        <h2 style="color:#17396B;margin-top:0;">EMI Facility May Be Available!</h2>
        <p style="color:#39485C;line-height:1.7;">
            Interested in Health Insurance? Contact SivaSecure to check whether
            an EMI option is available for your selected eligible policy and to
            understand the instalment terms, charges and conditions.
        </p>
        <b style="color:#17396B;">For EMI enquiries: WhatsApp 9030669849</b>
    </div>
    """,
    unsafe_allow_html=True,
)

st.link_button(
    "💬 Enquire About Health Insurance EMI",
    whatsapp_link(
        "Hello SivaSecure, I am interested in Health Insurance and would like to check whether EMI is available for an eligible policy."
    ),
    type="primary",
)


# -------------------- WHY CHOOSE SIVASECURE --------------------

st.markdown(
    '<div class="section-heading">Why Connect With SivaSecure?</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="section-description">A convenient starting point for discussing your financial protection and planning needs.</div>',
    unsafe_allow_html=True,
)

why1, why2, why3 = st.columns(3, gap="large")
why_items = [
    ("🛡️", "Six Services, One Roof", "Explore six important insurance and investment service categories in one place."),
    ("🤝", "Personal Assistance", "Connect with an advisor to discuss your requirements and understand available options."),
    ("📞", "Easy Enquiry", "Reach SivaSecure directly by phone or WhatsApp for your questions."),
]
for col, (icon, title, body) in zip((why1, why2, why3), why_items):
    with col:
        st.markdown(
            f"""
            <div class="about-panel" style="min-height:170px;">
                <div style="font-size:32px;">{icon}</div>
                <h3 style="color:{NAVY};margin:8px 0;">{title}</h3>
                <p style="color:#526176;line-height:1.6;">{body}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


# -------------------- SHIVAKUMAR PROFILE --------------------

st.markdown(
    '<div class="section-heading">Meet Your Financial Advisor</div>',
    unsafe_allow_html=True,
)
advisor_photo, advisor_info = st.columns([1, 1.7], gap="large", vertical_alignment="center")

with advisor_photo:
    st.image(
        image_path("shivakumar_advisor_original.webp"),
        use_container_width=True,
    )

with advisor_info:
    st.markdown(
        f"""
        <div class="advisor-panel">
            <div style="color:{GOLD};font-size:13px;font-weight:800;letter-spacing:1.5px;">
                SIVASECURE
            </div>
            <h1 style="color:{NAVY};margin:8px 0 2px;">Shivakumar</h1>
            <h3 style="color:#53647B;margin:0 0 16px;">Financial Advisor</h3>
            <p style="color:{TEXT};line-height:1.8;">
                Shivakumar is the financial advisor associated with SivaSecure.
                He helps customers start conversations about insurance protection
                and investment planning across the six service categories offered
                by SivaSecure.
            </p>
            <div class="feature-pill">Health Insurance</div>
            <div class="feature-pill">Life Insurance</div>
            <div class="feature-pill">Motor Insurance</div>
            <div class="feature-pill">Mutual Funds</div>
            <div class="feature-pill">Child Plans</div>
            <div class="feature-pill">Retirement Plans</div>
            <p style="font-size:17px;color:{NAVY};margin-top:20px;">
                <b>Call / WhatsApp: 9030669849</b>
            </p>
            <p style="font-size:16px;color:{NAVY};">
                <b>Website: www.sivasecure.com</b>
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.link_button(
        "Contact Shivakumar on WhatsApp",
        whatsapp_link(
            "Hello Shivakumar, I would like to discuss my insurance and investment requirements."
        ),
        type="primary",
    )


# -------------------- CUSTOMER ENQUIRY FORM --------------------

st.markdown(
    '<div class="section-heading">Send Us an Enquiry</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="section-description">Fill in your details and continue to WhatsApp to send your enquiry.</div>',
    unsafe_allow_html=True,
)

with st.form("sivasecure_customer_enquiry"):
    customer_name = st.text_input("Your name")
    customer_phone = st.text_input("Your mobile number")
    interested_service = st.selectbox(
        "Select the service you are interested in",
        [
            "Health Insurance",
            "Health Insurance EMI",
            "Life Insurance",
            "Motor Insurance",
            "Mutual Funds",
            "Child Plans",
            "Retirement Plans",
            "More than one service",
        ],
    )
    customer_message = st.text_area("Your message (optional)")
    submitted = st.form_submit_button("Prepare WhatsApp Enquiry", type="primary")

if submitted:
    if not customer_name.strip() or not customer_phone.strip():
        st.warning("Please enter your name and mobile number.")
    else:
        enquiry = (
            "Hello SivaSecure, I would like to make an enquiry.\n"
            f"Name: {customer_name.strip()}\n"
            f"Mobile: {customer_phone.strip()}\n"
            f"Interested in: {interested_service}\n"
            f"Message: {customer_message.strip() or 'Not provided'}"
        )
        st.success("Your enquiry is ready. Open WhatsApp below and press Send.")
        st.link_button(
            "Open WhatsApp to Send Enquiry",
            whatsapp_link(enquiry),
            type="primary",
        )


# -------------------- CONTACT / FOOTER --------------------

st.markdown(
    '<div class="section-heading">Contact SivaSecure</div>',
    unsafe_allow_html=True,
)

contact_a, contact_b, contact_c = st.columns(3, gap="large")
with contact_a:
    st.markdown("### 📞 Call Us")
    st.write("9030669849")
with contact_b:
    st.markdown("### 💬 WhatsApp")
    st.link_button(
        "Chat with SivaSecure",
        whatsapp_link("Hello SivaSecure, I would like to connect with you."),
        use_container_width=True,
    )
with contact_c:
    st.markdown("### 🌐 Website")
    st.write("www.sivasecure.com")
    st.link_button(
        "Visit SivaSecure Website",
        "https://www.sivasecure.com",
        use_container_width=True,
    )

st.markdown(
    """
    <div class="footer">
        <h2 style="color:white;margin:0;">SivaSecure</h2>
        <p style="color:#E7EEF9;font-size:16px;">Insurance &amp; Investment Services</p>
        <p style="color:white;"><b>Shivakumar – Financial Advisor</b></p>
        <p style="color:white;">Call / WhatsApp: <b>9030669849</b></p>
        <p style="color:white;">www.sivasecure.com</p>
        <p style="color:#D8E4F5;font-size:13px;margin-bottom:0;">
            Your Protection. Your Family. Your Financial Future.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <p class="muted-note" style="margin-top:16px;">
        Insurance coverage, premiums, exclusions, waiting periods and eligibility
        depend on the insurer and selected policy. Health Insurance EMI availability
        is subject to product eligibility, provider approval and applicable terms
        and charges. Mutual fund investments are subject to market risks. Read all
        scheme-related documents carefully. No investment return or claim outcome
        is guaranteed.
    </p>
    """,
    unsafe_allow_html=True,
)
