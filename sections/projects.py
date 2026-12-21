import streamlit as st


# ----------------------------------------------------------------------
# Helpers: mọi dự án dùng chung một khung -> thêm dự án mới chỉ cần gọi project(...)
# ----------------------------------------------------------------------
THEMES = {
    "green":  ("#f0fdf4", "#16a34a", "#166534"),
    "violet": ("#f5f3ff", "#8b5cf6", "#4c1d95"),
    "blue":   ("#f0f7ff", "#2563eb", "#1e40af"),
    "orange": ("#fff7ed", "#f97316", "#9a3412"),
    "teal":   ("#f0fdfa", "#0d9488", "#115e59"),
    "slate":  ("#f8fafc", "#475569", "#1e293b"),
}


def highlight_card(label, value, note, theme="blue", big=False):
    bg, accent, dark = THEMES[theme]
    value_html = (
        f'<h2 style="margin:0; color:{accent}; font-size: 2.2em;">{value}</h2>' if big
        else f'<p style="color:{accent}; font-weight:800; font-size:1.2em; margin:5px 0;">{value}</p>'
    )
    st.markdown(f"""
    <div style="background-color: {bg}; padding: 20px; border-radius: 12px; border-left: 5px solid {accent}; margin-bottom: 20px;">
        <h4 style="margin:0; color:{dark}; font-size: 0.9em; letter-spacing: 1px;">{label}</h4>
        {value_html}
        <p style="color:#64748b; font-size:0.85em; margin-top: 5px;">{note}</p>
    </div>
    """, unsafe_allow_html=True)


def project(title, meta, card, body, stack, divider=True):
    """title, meta (nơi làm · thời gian), card (dict cho highlight_card), body (markdown), stack (caption)"""
    st.subheader(title)
    st.caption(meta)
    col_left, col_right = st.columns([1, 1.2])
    with col_left:
        highlight_card(**card)
    with col_right:
        st.markdown(body)
        st.caption(f"Tech Stack: {stack}")
    if divider:
        st.divider()


# ----------------------------------------------------------------------
# PAGE
# ----------------------------------------------------------------------
def projects():
    st.title("🚀 Strategic Projects Portfolio")
    st.markdown(
        "<p style='color: #64748b;'>LLM automation in live air-cargo operations, plus work in Computer Vision, "
        "Quantitative Finance and combinatorial optimization. Newest projects first.</p>",
        unsafe_allow_html=True)
    st.write("---")

    tab_ai, tab_cv, tab_quant= st.tabs(
        ["🤖 AI Automation", "👁️ Computer Vision", "📈 Quant & Data"]
    )

    # ==================================================================
    # TAB: AI AUTOMATION
    # ==================================================================
    with tab_ai:
        project(
            "📋 Build-up Plan → Manifest & FFM: Hermes Outage Fallback",
            "SCSC Terminal · 10/2026 - 11/2026 · NEW",
            dict(label="BUSINESS CONTINUITY", value="Hermes Outage Fallback",
                 note="Cargo documentation keeps moving when the main cargo system is down.", theme="teal"),
            """
            **Description:** When the Hermes cargo system fails, handwritten build-up plans still have to become
            cargo manifests and FFM messages before flights can close. This pipeline does that on demand.

            **Technical Implementation:**
            * **Handwriting Extraction:** **Gemma4 (12B)** served locally via **Ollama** reads handwritten build-up
              plans and loading sheets from images or PDFs, so cargo data never leaves the company network.
            * **Document Generation:** Maps the extracted fields into the standard **Cargo Manifest** layout (.docx)
              and the **FFM flight-manifest message** format.
            * **Fallback by Design:** Runs only during outages; it backs Hermes up, it does not replace it.

            **Roadmap:**
            * Fine-tune Gemma4 on the company's own handwriting samples (upper/lowercase, digits).
            * Move fine-tuning and serving to AWS for a load of about 10 bills at a time.
            """,
            "Gemma4 (Ollama), Python, Document Generation (.docx), IATA FFM",
        )

        project(
            "🛍️ TrendPulse AI: Automated Fashion Intelligence & Market Research",
            "Freelance (Fitwear Market Intelligence Engine) · 01/2026 - 04/2026",
            dict(label="ARCHITECTURAL ROLE", value="Intelligence Orchestrator",
                 note="Built a 10x faster market research pipeline compared to manual analysis.", theme="green"),
            """
            **Description:** A multi-agent automation system for deep-dive market research in the fashion and
            fitness-wear industry (South Korea & Vietnam).

            **Technical Architecture:**
            * **Multi-API Orchestration:** Hybrid pipeline integrating **Perplexity API** for real-time web-scale
              discovery and **Gemini 3.1 Flash** for high-speed synthesis and reasoning.
            * **Targeted Web Scraping:** Custom scrapers harvest product data (descriptions, SKUs, pricing) from
              leading global and South Korean fitness brands.
            * **Cost Control:** Context management techniques keep token usage and API costs down.
            * **Cognitive Synthesis Engine:** Prompts turn raw unstructured data into strategic reports covering:
                * **Design & Silhouette Trends:** emerging cuts and styles.
                * **Color & Material Analytics:** trending palettes and fabric innovations.
                * **Dynamic Pricing Strategy:** competitor price points and market positioning.

            **Outcome:**
            * Delivers a data-backed **Fashion Trend Report** in minutes, enabling rapid response to market shifts.
            """,
            "Gemini 3.1 Flash, Perplexity API, Python, Selenium, Data Orchestration",
        )

        project(
            "📄 Intelligent Document Processing (IDP): Air Waybill Automation",
            "SCSC Terminal · 07/2025 - 10/2025",
            dict(label="IMPACT", value="-70%", note="Manual data entry for Air Waybills (AWB)",
                 theme="violet", big=True),
            """
            **Description:** An LLM-driven pipeline that digitizes and processes **Air Waybills (AWB)** for
            air-cargo terminal operations.

            **Technical Implementation:**
            * **Document Extraction:** **Gemma4** parses complex AWB layouts and pulls out critical fields such as
              **Consignee details, Cargo Weight and Port of Origin**.
            * **JSON Tool-Calling:** Structured outputs follow a fixed schema, so downstream systems receive
              predictable data.
            * **Validation Layer:** Data validation steps check every record before it reaches the core system.

            **Outcome:**
            * Reduced manual data entry by **70%** while keeping a validation gate on data quality.
            """,
            "Gemma4, OCR / IDP, JSON Tool-Calling, Python Automation",
        )

        project(
            "🎙️ Cognitive Voice Interface & Intelligent Retrieval",
            "Personal project",
            dict(label="TECHNOLOGY", value="GenAI Integration", note="Powered by Gemini 3.0 Pro", theme="orange"),
            """
            **Description:** An end-to-end workflow that turns spoken commands into structured information retrieval.

            **Technical Implementation:**
            * **Speech-to-Reasoning Pipeline:** Captures voice input, converts it to text and uses **Gemini AI**
              for intent recognition and query synthesis.
            * **Prompt Engineering:** Prompts tuned so the assistant returns relevant, structured results.

            **Outcome:**
            * A hands-free interaction model for information retrieval, improving accessibility.
            """,
            "Gemini API, Python, NLP, Speech Recognition, Streamlit",
            divider=False,
        )

    # ==================================================================
    # TAB: COMPUTER VISION
    # ==================================================================
    with tab_cv:
        project(
            "👗 AI-Powered Virtual Tailor: Contactless Body Measurement",
            "Freelance · 06/2023 - 10/2023",
            dict(label="BUSINESS IMPACT", value="80% Precision",
                 note='Solving the "Sizing Gap" in fashion e-commerce with instant sizing.', theme="violet"),
            """
            **Technical Deep Dive:**
            Developed a **markerless anthropometric system** that extracts body measurements from standard
            2D camera feeds in real time.

            * **Pose Estimation Engine:** **MediaPipe Pose** tracks 33 3D landmarks, robust to occlusions and
              varied postures.
            * **Geometric Calibration:** Without depth sensors, a **reference-based calibration algorithm** turns
              pixel distances into centimetres using the user's height or background references.
            * **Virtual Sizing Logic:** Maps shoulder width, chest circumference and torso length to apparel sizes
              (S/M/L/XL) for specific brand size charts.
            """,
            "MediaPipe Pose, OpenCV, Computational Geometry, Python",
        )

        project(
            "🚦 Smart Traffic Monitoring & Violation Detection",
            "FPT Information System (FIS) · 03/2023 - 06/2023",
            dict(label="FOCUS", value="Real-Time, Multi-Camera",
                 note="Low-latency video analytics for traffic operations.", theme="blue"),
            """
            **Technical Implementation:**
            * **Detection Modules:** Real-time traffic congestion, obstacle and **license plate recognition**
              modules built with **OpenCV**.
            * **Pipeline Optimization:** Multi-camera concurrent video processing tuned for low latency.
            """,
            "OpenCV, Python, Video Processing",
        )

        project(
            "🔍 Deep Lip Reading: Vietnamese Visual-to-Text Pipeline",
            "University project · 2023",
            dict(label="KEY ACHIEVEMENT", value="Idiomatic Accuracy",
                 note="Transcription of complex Vietnamese proverbs from silent video.", theme="green"),
            """
            **Technical Implementation:**
            * **Architecture:** End-to-end **LipNet** pipeline (Spatiotemporal CNN + Bi-GRU) mapping silent video
              directly to text.
            * **Transfer Learning:** Fine-tuned on a custom **Vietnamese dataset**, adapting phoneme recognition to
              tonal nuances.
            * **Feature Extraction:** **MediaPipe** lip-region tracking with spatiotemporal normalization at 25fps.
            * **CTC Loss Optimization:** Improved alignment between visual sequences and text output.

            **Impact:** Shows the potential of visual-only speech recognition for assistive technology and noisy
            environments.
            """,
            "TensorFlow, MediaPipe, OpenCV, Spatiotemporal Modeling",
            divider=False,
        )

    # ==================================================================
    # TAB: QUANT & DATA
    # ==================================================================
    with tab_quant:
        project(
            "📦 Predictive Logistics: Demand Forecasting & Workforce Optimization",
            "SCSC Terminal · 08/2024 - 11/2024",
            dict(label="PRIMARY GOAL", value="Operational Excellence",
                 note="Data-driven resource allocation", theme="green"),
            """
            **Methodology & Implementation:**
            * **Time-Series Modeling:** Forecasting models (**Prophet, XGBoost, ARIMA**) for seasonality and
              volatility in cargo and commodity throughput.
            * **Feature Engineering:** **Exogenous variables** such as flight schedules, macroeconomic indicators and
              public holidays.
            * **Resource Mapping:** Volume forecasts translated into **Manpower Planning** across peak and off-peak windows.

            **Business Impact:**
            * Lower labor overhead and overtime by aligning staff supply with predicted cargo demand.
            * Resources available during peak surges to protect service levels.
            """,
            "Time-Series Analysis, Scikit-learn, SQL, Power BI",
        )

        project(
            "📈 Systematic Quantitative Trading: VN30F1M Alpha Generation",
            "Finpros · 10/2023 - 02/2024",
            dict(label="KEY PERFORMANCE", value="+30% ROI", note="Out-of-sample backtesting results",
                 theme="blue", big=True),
            """
            **Methodology & Implementation:**
            * **Alpha Factor Engineering:** Predictive alpha factors based on **Market Microstructure** and
              **Order Flow** in the Vietnam derivatives market (VN30F1M).
            * **Backtesting Engine:** Vectorized backtesting on **5+ years** of market data with **slippage**,
              transaction costs and liquidity constraints.
            * **Risk Management:** Real-time risk controls and portfolio optimization targeting **Sharpe Ratio**
              with strict drawdown limits.

            **Business Impact:**
            * An automated trading system with optimized execution latency.
            * Evidence that **Statistical Arbitrage** strategies can work in emerging derivatives markets.
            """,
            "Python, Pandas, Quantitative Modeling, Vectorized Backtesting",
            divider=False,
        )

