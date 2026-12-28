import streamlit as st


def _footer(color):
    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; justify-content:center;">
            <p style="font-weight:bold; color:{color};">Created with ❤️ by Anjali Verma</p>
        </div>
    """, unsafe_allow_html=True)


def footer_home():
    _footer("white")


def footer_dashboard():
    _footer("black")