import streamlit as st

def skills():
    st.title("⚒️ Technical Expertise")
    st.markdown("<p style='color: #64748b;'>A comprehensive overview of my technical proficiency and specialized toolkits.</p>", unsafe_allow_html=True)
    st.write("---")

    # CSS tinh chỉnh cho hệ thống Skill Tags
    st.markdown("""
        <style>
        .skill-category-card {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            padding: 20px;
            border-radius: 12px;
            margin-bottom: 20px;
            transition: all 0.3s ease;
        }
        .skill-category-card:hover {
            border-color: #3b82f6;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
        }
        .category-title {
            color: #1e293b;
            font-size: 1.1rem;
            font-weight: 700;
            margin-bottom: 15px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .skill-tag {
            display: inline-block;
            background-color: #f1f5f9;
            color: #475569;
            padding: 4px 12px;
            border-radius: 6px;
            font-size: 0.85rem;
            font-weight: 600;
            margin: 4px;
            border: 1px solid #e2e8f0;
        }
        .skill-tag:hover {
            background-color: #3b82f6;
            color: #ffffff;
            border-color: #3b82f6;
        }
        </style>
    """, unsafe_allow_html=True)

    # Chia cột để tối ưu không gian
    col1, col2 = st.columns(2, gap="large")

    with col1:
        # Nhóm 1: Core Programming
        st.markdown("""
            <div class="skill-category-card">
                <div class="category-title">💻 Programming Languages</div>
                <span class="skill-tag">Python (Expert)</span>
                <span class="skill-tag">C++</span>
                <span class="skill-tag">SQL (PostgreSQL)</span>
            </div>
        """, unsafe_allow_html=True)

        # Nhóm 5: IT Systems (kinh nghiệm vận hành tại SCSC & Neyu)
        st.markdown("""
            <div class="skill-category-card">
                <div class="category-title">🖥️ IT Systems & Operations</div>
                <span class="skill-tag">Windows / Linux Administration</span>
                <span class="skill-tag">Server & Network Maintenance</span>
                <span class="skill-tag">L1/L2 Technical Support</span>
                <span class="skill-tag">Access Provisioning</span>
                <span class="skill-tag">SQL via Jenkins</span>
                <span class="skill-tag">Remote Troubleshooting</span>
            </div>
        """, unsafe_allow_html=True)

        # Nhóm 2: AI & Computer Vision
        st.markdown("""
            <div class="skill-category-card">
                <div class="category-title">🤖 AI & LLM Integration</div>
                <span class="skill-tag">Gemini API</span>
                <span class="skill-tag">Gemma4 (Local via Ollama)</span>
                <span class="skill-tag">Agentic Workflows</span>
                <span class="skill-tag">JSON Tool-Calling</span>
                <span class="skill-tag">Prompt Engineering</span>
                <span class="skill-tag">Token / Context Optimization</span>
                <span class="skill-tag">Document AI (OCR / IDP)</span>
                <span class="skill-tag">LangChain</span>
                <span class="skill-tag">OpenCV</span>
                <span class="skill-tag">MediaPipe</span>
                <span class="skill-tag">YOLO</span>
                <span class="skill-tag">CNN</span>
                <span class="skill-tag">Transformer</span>
                <span class="skill-tag">TensorFlow</span>
                <span class="skill-tag">PyTorch</span>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        # Nhóm 3: Data Engineering & BI
        st.markdown("""
            <div class="skill-category-card">
                <div class="category-title">📊 Data, BI & Optimization</div>
                <span class="skill-tag">Power BI (DAX)</span>
                <span class="skill-tag">Power Query</span>
                <span class="skill-tag">Pandas/NumPy</span>
                <span class="skill-tag">Matplotlib/Seaborn</span>
                <span class="skill-tag">ETL Processes</span>
                <span class="skill-tag">Time-Series Forecasting</span>
                <span class="skill-tag">Simulated Annealing</span>
                <span class="skill-tag">Combinatorial Optimization</span>
            </div>
        """, unsafe_allow_html=True)

        # Nhóm 4: Automation & Scraping (Được làm mới hoàn toàn)
        st.markdown("""
            <div class="skill-category-card">
                <div class="category-title">⚙️ Automation</div>
                <span class="skill-tag">Build Automation Workflows</span>
                <span class="skill-tag">Web Scraping</span>
                <span class="skill-tag">Selenium / Playwright</span>
                <span class="skill-tag">BeautifulSoup</span>
                <span class="skill-tag">API Integration</span>
                <span class="skill-tag">Data Extraction Pipelines</span>
                <span class="skill-tag">Git/GitHub</span>
                <span class="skill-tag">Streamlit</span>
            </div>
        """, unsafe_allow_html=True)

    st.write("---")
    st.markdown("##### 🌐 Language Proficiency")

    # Sử dụng cột để phân bổ ngôn ngữ chuyên nghiệp
    lang_col1, lang_col2 = st.columns(2)

    with lang_col1:
        st.markdown("""
                <div style="background-color: #f8fafc; padding: 15px; border-radius: 10px; border-left: 5px solid #3b82f6;">
                    <span style="font-weight: 700; color: #1e293b;">Vietnamese</span>
                    <span style="color: #64748b; font-size: 0.85rem; margin-left: 10px;">Native Speaker</span>
                    <div style="background-color: #e2e8f0; height: 6px; border-radius: 3px; margin-top: 10px;">
                        <div style="background-color: #3b82f6; width: 100%; height: 6px; border-radius: 3px;"></div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

    with lang_col2:
        st.markdown("""
                <div style="background-color: #f8fafc; padding: 15px; border-radius: 10px; border-left: 5px solid #10b981;">
                    <span style="font-weight: 700; color: #1e293b;">English</span>
                    <span style="color: #64748b; font-size: 0.85rem; margin-left: 10px;">Professional Working Proficiency</span>
                    <div style="background-color: #e2e8f0; height: 6px; border-radius: 3px; margin-top: 10px;">
                        <div style="background-color: #10b981; width: 85%; height: 6px; border-radius: 3px;"></div>
                    </div>
                </div>
            """, unsafe_allow_html=True)