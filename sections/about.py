import streamlit as st
from pathlib import Path


def about():
    col1, col2 = st.columns([1.1, 2], gap="large")

    with col1:
        st.image("assets/avatar.jpg", use_container_width=True)
        st.markdown("""
            <div style="text-align: center; color: #6b7280; font-size: 0.9em; margin-top: -10px;">
                📍 Ho Chi Minh City, Vietnam<br>
                📧 220803duy@gmail.com
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.title("Nguyễn Hoàng Duy")
        st.write("#### *Building LLM Automation That Runs in Real Operations*")
        st.divider()

        # Section: Current roles
        st.markdown("##### 💼 Currently")
        st.markdown(
            "**IT Support Specialist & Automation Lead** | SCSC Terminal (Saigon Cargo Service Corporation) "
            "• 05/2024 - Present"
        )
        st.caption(
            "Building LLM pipelines for air-cargo documents (AWB extraction, build-up plan to manifest & FFM) "
            "on top of day-to-day system administration."
        )
        st.markdown("**Competitive Programming Instructor** | FUNiX • 05/2025 - Present")

        # Section: Education
        st.markdown("##### 🎓 Education")
        st.markdown("**Bachelor of Science in Artificial Intelligence** | FPT University (2021 - 2024)")
        st.caption("GPA 3.3/4.0 • Focus: Deep Learning, Computer Vision & Data Science")

        st.markdown("##### 🚀 AI Business Focus")
        st.markdown("""
        <style>
            .focus-tag {
                display: inline-block;
                background-color: #eff6ff;
                border-radius: 6px;
                padding: 4px 12px;
                margin: 3px;
                font-family: 'Inter', sans-serif;
                font-size: 0.85em;
                font-weight: 600;
                color: #1e40af;
                border: 1px solid #bfdbfe;
                box-shadow: 1px 1px 2px rgba(0,0,0,0.05);
            }
        </style>
        <div>
            <span class="focus-tag">Cost Efficiency via Automation</span>
            <span class="focus-tag">Business Continuity Fallbacks</span>
            <span class="focus-tag">Competitive Market Intelligence</span>
            <span class="focus-tag">LLM-Powered Decision Support</span>
            <span class="focus-tag">Actionable BI Insights</span>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        st.markdown("##### 🧠 Core Competencies")
        c1, c2, c3 = st.columns(3)

        with c1:
            st.info("""
            **Document AI & Automation**
            - **Handwriting Extraction:** Local LLMs (Gemma4) on cargo paperwork.
            - **Message Generation:** Manifests & FFM from extracted data.
            - **Workflow Automation:** Scraping, APIs, n8n.
            """)

        with c2:
            st.success("""
            **AI & LLM Solutions**
            - **Agentic Workflows:** Multi-step AI agents.
            - **Tool-Calling:** Validated JSON outputs into core systems.
            - **Cost Control:** Context & token optimization.
            """)

        with c3:
            st.warning("""
            **Data & Optimization**
            - **Forecasting:** Time-series for workforce planning.
            - **Optimization:** Simulated annealing, combinatorial search.
            - **BI:** Streamlit & Power BI dashboards.
            """)

        st.write("---")

        try:

            BASE_DIR = Path(__file__).resolve().parent.parent  # -> Porfolio/
            pdf_path = BASE_DIR / "assets" / "CV_NguyenHoangDuy.pdf"

            if pdf_path.exists():
                st.download_button(
                    label="📥 DOWNLOAD MY CV",
                    data=pdf_path.read_bytes(),
                    file_name="CV_NguyenHoangDuy.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                )
            else:
                st.error(f"File không tìm thấy tại: {pdf_path}")

        except Exception as e:
            st.error(f"Đã xảy ra lỗi: {e}")
