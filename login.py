
import streamlit as st
from core.admin import verify_admin


def show_login():

    # Custom CSS and Animated Background
    st.markdown("""
    <style>

    /* Main Navy Blue Background */
    .stApp {
        background: linear-gradient(
            135deg,
            #07111f,
            #102746,
            #07111f,
            #142b4a
        );
        background-size: 300% 300%;
        animation: backgroundMove 12s ease infinite;
        overflow: hidden;
    }

    @keyframes backgroundMove {
        0% {
            background-position: 0% 50%;
        }
        50% {
            background-position: 100% 50%;
        }
        100% {
            background-position: 0% 50%;
        }
    }

    /* Moving Glowing Lights */
    .stApp::before,
    .stApp::after {
        content: "";
        position: fixed;
        width: 350px;
        height: 350px;
        border-radius: 50%;
        background: radial-gradient(
            circle,
            rgba(37, 99, 235, 0.30),
            rgba(37, 99, 235, 0)
        );
        pointer-events: none;
        z-index: 0;
        animation: lightMove 12s ease-in-out infinite alternate;
    }

    .stApp::before {
        top: 5%;
        left: -100px;
    }

    .stApp::after {
        bottom: 0;
        right: -100px;
        animation-delay: 3s;
        animation-duration: 15s;
    }

    @keyframes lightMove {
        0% {
            transform: translate(0, 0) scale(1);
        }
        50% {
            transform: translate(120px, 80px) scale(1.3);
        }
        100% {
            transform: translate(220px, -60px) scale(0.9);
        }
    }

    /* Floating Particles */
    .particles {
        position: fixed;
        inset: 0;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }

    .particles span {
        position: absolute;
        bottom: -20px;
        width: 5px;
        height: 5px;
        background: #60a5fa;
        border-radius: 50%;
        box-shadow: 0 0 12px #3b82f6;
        animation: floatUp 12s linear infinite;
    }

    .particles span:nth-child(1) {
        left: 10%;
        animation-delay: 0s;
    }

    .particles span:nth-child(2) {
        left: 25%;
        animation-delay: 3s;
        animation-duration: 15s;
    }

    .particles span:nth-child(3) {
        left: 40%;
        animation-delay: 5s;
        animation-duration: 11s;
    }

    .particles span:nth-child(4) {
        left: 60%;
        animation-delay: 1s;
        animation-duration: 14s;
    }

    .particles span:nth-child(5) {
        left: 75%;
        animation-delay: 4s;
        animation-duration: 13s;
    }

    .particles span:nth-child(6) {
        left: 90%;
        animation-delay: 2s;
        animation-duration: 16s;
    }

    @keyframes floatUp {
        0% {
            transform: translateY(0) scale(0.5);
            opacity: 0;
        }
        20% {
            opacity: 0.8;
        }
        80% {
            opacity: 0.6;
        }
        100% {
            transform: translateY(-110vh) scale(1.4);
            opacity: 0;
        }
    }

    /* Login Page Layout */
    .block-container {
        max-width: 650px;
        padding-top: 5rem;
        position: relative;
        z-index: 1;
    }

    /* Main Heading */
    .main-title {
        text-align: center;
        color: white;
        font-size: 35px;
        font-weight: bold;
        letter-spacing: 2px;
        text-shadow: 0 0 15px rgba(59, 130, 246, 0.5);
    }

    .sub-title {
        text-align: center;
        color: #60a5fa;
        font-size: 17px;
        margin-bottom: 35px;
        letter-spacing: 1px;
    }

    /* Welcome Text */
    .welcome {
        text-align: center;
        color: white;
        font-size: 27px;
        font-weight: bold;
    }

    .description {
        text-align: center;
        color: #cbd5e1;
        margin-bottom: 25px;
    }

    /* Input Labels */
    label {
        color: white !important;
    }

    /* Input Fields */
    div[data-baseweb="input"] {
        background-color: #17263d;
        border: 1px solid #334b6d;
        border-radius: 8px;
    }

    div[data-baseweb="input"] input {
        color: white !important;
    }

    /* Login Button */
    div.stFormSubmitButton > button {
        background: linear-gradient(90deg, #2563eb, #3b82f6);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: bold;
        height: 45px;
        width: 100%;
        transition: all 0.3s ease;
    }

    div.stFormSubmitButton > button:hover {
        background: linear-gradient(90deg, #1d4ed8, #2563eb);
        color: white;
        box-shadow: 0 0 20px rgba(59, 130, 246, 0.6);
        transform: translateY(-2px);
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #94a3b8;
        font-size: 12px;
        margin-top: 45px;
    }

    /* Keep Login Content Above Background */
    [data-testid="stMainBlockContainer"] {
        position: relative;
        z-index: 1;
    }

    </style>

    <!-- Animated Floating Particles -->
    <div class="particles">
        <span></span>
        <span></span>
        <span></span>
        <span></span>
        <span></span>
        <span></span>
    </div>

    """, unsafe_allow_html=True)


    # Login Page Heading
    st.markdown(
        '<div class="main-title">🛒 RETAIL SALES</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">MANAGEMENT AND ANALYTICS SYSTEM</div>',
        unsafe_allow_html=True
    )


    # Welcome Section
    st.markdown(
        '<div class="welcome">Welcome!</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="description">'
        'Please login to access the Admin Portal.'
        '</div>',
        unsafe_allow_html=True
    )


    # Admin Login Form
    with st.form("admin_login_form"):

        username = st.text_input(
            "Username",
            placeholder="Enter your username"
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password"
        )

        login_button = st.form_submit_button(
            "Login",
            use_container_width=True
        )


        # Login Verification
        if login_button:

            if verify_admin(username, password):

                st.session_state["logged_in"] = True

                st.success("Login Successful!")

                st.rerun()

            else:

                st.error("Invalid Username or Password")


    # Footer
    st.markdown(
        '<div class="footer">'
        '© 2026 Retail Sales Management System | Admin Portal'
        '</div>',
        unsafe_allow_html=True
    )
