"""Tạo CV (bản AI & Automation) cho portfolio.
Chạy: python resume.py  ->  assets/CV_NguyenHoangDuy.pdf (file mà trang About cho tải về)
"""
from pathlib import Path

from fpdf import FPDF, XPos, YPos

# Ghi vào thư mục assets cạnh file này, chạy được trên mọi máy (không phụ thuộc ổ D:)
OUTPUT_DIR = Path(__file__).resolve().parent / "assets"


class ExecutiveTechCV(FPDF):
    def __init__(self):
        super().__init__('P', 'mm', 'A4')
        self.color_navy = (13, 27, 62)
        self.color_accent = (26, 35, 126)
        self.color_text = (30, 39, 46)
        self.color_subtext = (70, 80, 90)
        self.set_margins(12, 12, 12)
        self.set_auto_page_break(auto=True, margin=12)

    def header_section(self, name, role_line, contact_info, portfolio_url=None):
        self.set_fill_color(*self.color_navy)
        self.rect(0, 0, 210, 44, 'F')

        self.set_y(11)
        self.set_font('helvetica', 'B', 28)
        self.set_text_color(255, 255, 255)
        self.cell(0, 13, name.upper(), align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        self.set_font('helvetica', 'B', 11)
        self.set_text_color(160, 200, 255)
        self.cell(0, 6, role_line, align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        self.set_font('helvetica', '', 10)
        self.set_text_color(220, 220, 220)
        full_contact = f"{contact_info}  |  " if portfolio_url else contact_info
        link_text = "Portfolio Website" if portfolio_url else ""
        self.set_font('helvetica', 'B', 10)
        link_w = self.get_string_width(link_text)
        self.set_font('helvetica', '', 10)
        text_width = self.get_string_width(full_contact) + link_w
        self.set_x((210 - text_width) / 2)
        self.write(9, full_contact)
        if portfolio_url:
            self.set_font('helvetica', 'B', 10)
            self.set_text_color(100, 210, 255)
            self.write(9, link_text, portfolio_url)
        self.set_y(48)

    def draw_section_title(self, title):
        self.ln(2)
        self.set_font('helvetica', 'B', 13.5)
        self.set_text_color(*self.color_navy)
        self.cell(0, 8, title.upper(), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        curr_y = self.get_y() - 1
        self.set_draw_color(*self.color_accent)
        self.set_line_width(1.2)
        self.line(self.l_margin, curr_y, self.l_margin + 30, curr_y)
        self.set_draw_color(200, 205, 210)
        self.set_line_width(0.3)
        self.line(self.l_margin + 30, curr_y, 210 - self.r_margin, curr_y)
        self.ln(3)

    def add_summary(self, text):
        self.set_font('helvetica', '', 10.5)
        self.set_text_color(*self.color_text)
        self.multi_cell(0, 5.5, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def add_entry(self, title, subtitle, date, description_list):
        # Không để tiêu đề mục bị tách khỏi phần mô tả khi sang trang
        self.set_font('helvetica', '', 10)
        n_lines = sum(len(self.multi_cell(182, 5.2, f"- {d}", dry_run=True, output="LINES"))
                      for d in description_list)
        needed = 11.5 + 5.2 * n_lines
        if self.get_y() + needed > self.h - self.b_margin:
            self.add_page()
        self.set_font('helvetica', 'B', 11.5)
        self.set_text_color(*self.color_text)
        self.cell(140, 6, title, new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.set_font('helvetica', 'B', 10)
        self.set_text_color(*self.color_subtext)
        self.cell(46, 6, date, align='R', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        self.set_font('helvetica', 'I', 10.5)
        self.set_text_color(*self.color_accent)
        self.cell(0, 5.5, subtitle, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        self.set_font('helvetica', '', 10)
        self.set_text_color(*self.color_text)
        for item in description_list:
            self.set_x(self.l_margin + 4)
            self.multi_cell(182, 5.2, f"- {item}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2.5)

    def draw_company_header(self, company, dates):
        """Thanh tên công ty nền xám, mốc thời gian tổng căn phải"""
        if self.get_y() + 30 > self.h - self.b_margin:
            self.add_page()
        self.set_fill_color(236, 239, 244)
        self.set_font('helvetica', 'B', 11)
        self.set_text_color(*self.color_navy)
        self.cell(136, 7.5, f"  {company.upper()}", fill=True, new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.set_font('helvetica', 'B', 10)
        self.cell(50, 7.5, f"{dates}  ", fill=True, align='R', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2)

    def add_award_line(self, award, year):
        """Mỗi giải thưởng một dòng, năm căn phải"""
        self.set_font('helvetica', '', 10.5)
        self.set_text_color(*self.color_text)
        self.set_x(self.l_margin + 4)
        self.cell(152, 6.2, f"- {award}", new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.set_font('helvetica', 'B', 10)
        self.set_text_color(*self.color_subtext)
        self.cell(30, 6.2, year, align='R', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def add_skill_row(self, label, skills):
        self.set_font('helvetica', 'B', 10.5)
        self.set_text_color(*self.color_navy)
        self.cell(44, 6.5, f"{label}:", new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.set_font('helvetica', '', 10.5)
        self.set_text_color(*self.color_text)
        self.multi_cell(0, 6.5, skills, new_x=XPos.LMARGIN, new_y=YPos.NEXT)


NAME = "NGUYEN HOANG DUY"
CONTACT = "Ho Chi Minh City  |  (+84) 923 132 208  |  220803duy@gmail.com"
MY_LINK = "https://duy-nguyen-portfolio.streamlit.app/"

# Mỗi giải thưởng một dòng: (tên giải, năm)
AWARDS = [
    ("First Prize - Robocon Southern Vietnam (led technical architecture)", "2020"),
    ("First Prize - Apps4Vsmart, VinUniversity STEME DAY (mobile app design)", "2020"),
    ("Second Prize - HCMC City Contest of Science and Technology", "2020 - 2021"),
    ("Second Prize - HCMC City Contest of Science and Technology", "2019 - 2020"),
    ("Participant - 5th Ho Chi Minh City April Olympic Competition", "2018 - 2019"),
]



def build_ai_cv():
    cv = ExecutiveTechCV()
    cv.add_page()
    cv.header_section(NAME, "AI ENGINEER  |  LLM AUTOMATION  |  DATA & COMPUTER VISION", CONTACT, MY_LINK)

    cv.draw_section_title("Profile")
    cv.add_summary(
        "AI graduate (FPT University) who builds LLM-driven automation that runs in real operations: "
        "document extraction for air cargo, multi-step agent systems on the Gemini API, time-series "
        "forecasting and real-time computer vision. Hands-on IT operations background means the systems "
        "I build are designed to integrate safely with existing infrastructure."
    )

    cv.draw_section_title("Technical Skills")
    cv.add_skill_row("LLM & Agents", "Gemini API, Gemma4 (local via Ollama), Langchain, Prompt Engineering, JSON Tool-Calling, Agent Loops, Context/Token Optimization")
    cv.add_skill_row("Document AI", "OCR / Intelligent Document Processing (IDP), Handwriting Extraction, Data Validation")
    cv.add_skill_row("ML & Data", "Python, Time-Series Forecasting, ML Signal Generation, Backtesting, SQL")
    cv.add_skill_row("Computer Vision", "OpenCV, MediaPipe, Pose Estimation, License Plate Recognition, Multi-Camera Pipelines")

    cv.draw_section_title("Experience")

    # --- SCSC ---
    cv.draw_company_header("SCSC Terminal (Saigon Cargo Service Corporation)", "05/2024 - Present")
    cv.add_entry(
        "Build-up Plan to Manifest & FFM Automation", "Automation Lead (LLM Integration)", "10/2026 - 11/2026",
        ["Built a backup pipeline that extracts data from handwritten build-up plans with Gemma4 (run locally via Ollama) and generates cargo manifests and FFM flight-manifest messages.",
         "Keeps cargo documentation running when the Hermes system is down, as an on-demand fallback rather than a replacement."]
    )
    cv.add_entry(
        "Automated Document Processing (IDP)", "Automation Lead (LLM Integration)", "07/2025 - 10/2025",
        ["Pioneered an LLM-driven document extraction pipeline for Air Waybills (AWB) using Gemma4, reducing manual data entry by 70%.",
         "Engineered robust JSON tool-calling workflows and data validation steps to ensure secure, accurate core system integration."]
    )
    cv.add_entry(
        "Multivariate Production Forecasting", "Lead Data Analyst", "08/2024 - 11/2024",
        ["Architected time-series forecasting models for cargo and commodity volumes to optimize corporate workforce planning."]
    )
    cv.add_entry(
        "IT Support Specialist & System Administrator", "Infrastructure & Operations Department", "05/2024 - Present",
        ["Administer workstations, servers and network infrastructure that the automation systems above run on."]
    )

    # --- Freelance ---
    cv.draw_company_header("Freelance Projects", "06/2023 - 04/2026")
    cv.add_entry(
        "Fitwear Market Intelligence Engine", "System Architect (LLM & Agents)", "01/2026 - 04/2026",
        ["Architected a multi-step agent loop system using Gemini API to automate competitor tracking and sentiment analysis for SK & VN markets.",
         "Applied context management techniques to optimize token usage and control API costs while maintaining high accuracy."]
    )
    cv.add_entry(
        "AI Body Measurement Application", "Computer Vision Developer", "06/2023 - 10/2023",
        ["Built a contactless pose-estimation pipeline using MediaPipe for online clothing sizing in e-commerce, achieving 80% precision."]
    )

    # --- Finpros ---
    cv.draw_company_header("Finpros", "09/2023 - 02/2024")
    cv.add_entry(
        "Quantitative Alpha Generation Bot", "Algorithm Developer", "10/2023 - 02/2024",
        ["Engineered a VN30F1M trading bot utilizing ML-based predictive signal generation and backtested strategies on 5+ years of market data.",
         "Optimized execution latency and integrated real-time risk management protocols."]
    )

    # --- FIS ---
    cv.draw_company_header("FPT Information System (FIS)", "02/2023 - 07/2023")
    cv.add_entry(
        "Smart Traffic Monitoring & Violation Detection", "Computer Vision Developer", "03/2023 - 06/2023",
        ["Developed real-time traffic congestion, obstacle, and license plate recognition modules using OpenCV.",
         "Optimized multi-camera concurrent video processing pipelines for low-latency performance."]
    )

    cv.draw_section_title("Education")
    cv.add_entry("Bachelor of Science in Artificial Intelligence", "FPT University", "10/2021 - 12/2024",
                 ["GPA: 3.3/4.0 | Focus: Deep Learning, Computer Vision, Data Science & System Architecture."])

    cv.draw_section_title("Awards & Honors")
    for award, year in AWARDS:
        cv.add_award_line(award, year)

    OUTPUT_DIR.mkdir(exist_ok=True)
    cv.output(str(OUTPUT_DIR / "CV_NguyenHoangDuy.pdf"))
    return cv.pages_count


if __name__ == "__main__":
    pages = build_ai_cv()
    print(f"Saved {OUTPUT_DIR / 'CV_NguyenHoangDuy.pdf'} ({pages} page(s))")
