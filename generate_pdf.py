from fpdf import FPDF
import os

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Aadhaar Enrolment Trends Analysis', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, 'Page ' + str(self.page_no()) + '/{nb}', 0, 0, 'C')

def create_pdf():
    pdf = PDF()
    pdf.alias_nb_pages()
    pdf.add_page()
    pdf.set_font('Arial', '', 12)

    # 1. Problem Statement & Approach
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '1. Problem Statement and Approach', 0, 1)
    pdf.set_font('Arial', '', 12)
    problem_text = (
        "Problem: Identify meaningful patterns, trends, and anomalies in Aadhaar enrolment data "
        "to support informed decision-making.\n\n"
        "Approach: We analyzed the provided datasets using Python (Pandas/Matplotlib). "
        "We focused on temporal trends (enrolment over time), demographic distribution (age groups), "
        "and regional analysis (pincodes)."
    )
    pdf.multi_cell(0, 10, problem_text)
    pdf.ln(5)

    # 2. Datasets Used
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '2. Datasets Used', 0, 1)
    pdf.set_font('Arial', '', 12)
    dataset_text = (
        "Dataset: pune_aadhar.csv\n"
        "Columns Used:\n"
        "- date: For time-series analysis.\n"
        "- pincode: For regional analysis.\n"
        "- age_0_5, age_5_17, age_18_greater: For demographic analysis."
    )
    pdf.multi_cell(0, 10, dataset_text)
    pdf.ln(5)

    # 3. Methodology
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '3. Methodology', 0, 1)
    pdf.set_font('Arial', '', 12)
    methodology_text = (
        "- Data Cleaning: Loaded data, converted 'date' to datetime objects, filled missing values with 0.\n"
        "- Feature Engineering: Calculated 'total_enrolment' by summing age group counts.\n"
        "- Analysis: Aggregated data by date for trends and by pincode for regional distribution."
    )
    pdf.multi_cell(0, 10, methodology_text)
    pdf.ln(5)

    # 4. Data Analysis & Visualization
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '4. Data Analysis and Visualization', 0, 1)
    pdf.set_font('Arial', '', 12)
    pdf.cell(0, 10, 'Key Findings:', 0, 1)
    findings_text = (
        "- Temporal Trends: The line chart below shows the fluctuation of enrolments over time.\n"
        "- Age Distribution: The bar chart highlights which age groups are most active.\n"
        "- Regional Hotspots: Top pincodes indicate areas with highest activity."
    )
    pdf.multi_cell(0, 10, findings_text)
    pdf.ln(5)

    # Add Images
    images = [
        ('output/state_distribution.png', 'State-wise Enrolment Distribution'),
        ('output/trend_over_time.png', 'Daily Enrolment Trends'),
        ('output/age_distribution.png', 'Age Group Distribution'),
        ('output/top_pincodes.png', 'Top Pincodes')
    ]
    
    for img_path, title in images:
        if os.path.exists(img_path):
            pdf.add_page()
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 10, title, 0, 1, 'C')
            pdf.image(img_path, x=10, y=30, w=190)
            pdf.ln(140) 
        else:
            pdf.cell(0, 10, f"Image not found: {img_path}", 0, 1)

    # 5. Code
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '5. Code', 0, 1)
    pdf.set_font('Courier', '', 8)
    
    code_file = 'analysis.py'
    if os.path.exists(code_file):
        with open(code_file, 'r') as f:
            code_content = f.read()
        pdf.multi_cell(0, 5, code_content)
    else:
        pdf.cell(0, 10, "Code file not found.", 0, 1)

    # ... existing images ...
    # Add Advanced Images with descriptive headers
    
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '5. Deep Dive: Anomalies & Distribution', 0, 1)
    
    advanced_images = [
        ('output/age_state_heatmap.png', 'Age Demographics by State (Source of Focus)'),
        ('output/anomalies.png', 'Operational Anomalies Detected'),
        ('output/forecast.png', 'Demand Forecasting Signal')
    ]

    for img_path, title in advanced_images:
        if os.path.exists(img_path):
            pdf.ln(5)
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 10, title, 0, 1)
            pdf.image(img_path, x=10, w=180) # Auto height
            pdf.ln(5)

    # 6. Impact & Applicability
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '6. Impact & Applicability', 0, 1)
    pdf.set_font('Arial', '', 12)
    impact_text = (
        "Based on the trivariate analysis (Time, Geography, Demographics), we propose:\n\n"
        "1. Dynamic Resource Allocation: Shift enrolment kits to states with high under-5 population "
        "(visible in Heatmap) to catch early enrolments.\n"
        "2. Fraud Prevention: Investigate dates flagged in the 'Anomaly Detection' chart where "
        "enrolments spiked beyond 3-sigma limits.\n"
        "3. Capacity Planning: Use the 7-day rolling forecast to pre-book appointments and "
        "reduce citizen wait times."
    )
    pdf.multi_cell(0, 10, impact_text)

    # 7. Code Reference
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '7. Code Reference', 0, 1)
    pdf.set_font('Arial', '', 11)
    pdf.multi_cell(0, 10, "Full analysis logic including Anomaly Detection and forecasting is available in 'analysis.py' and the interactive 'comprehensive_analysis.ipynb' notebook.")

    # 8. Market Insights (NEW)
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '8. Market & Strategic Insights', 0, 1)
    
    market_text = (
        "Analysis of Enrolments vs Updates reveals key market dynamics:\n"
        "- Saturation Point: If 'Updates' consistently exceed 'New Enrolments', the identity market "
        "has reached maturity/saturation. The primary operational focus must shift from acquisition to service delivery.\n"
        "- Growth Engine: The pie chart below highlights the contribution of the 0-5 Age Group "
        "to new enrolments. If this is >50%, future growth is entirely dependent on birth rates."
    )
    pdf.set_font('Arial', '', 12)
    pdf.multi_cell(0, 10, market_text)
    
    market_images = [
        ('output/market_trends.png', 'Market Saturation: Acquisition vs Maintenance'),
        ('output/growth_engine.png', 'Growth Drivers (Child Enrolment Share)')
    ]
    
    for img_path, title in market_images:
        if os.path.exists(img_path):
            pdf.ln(5)
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 10, title, 0, 1)
            pdf.image(img_path, x=10, w=160)
            pdf.ln(5)

    pdf.output('Aadhaar_Analysis_Report.pdf')
    print("PDF generated successfully: Aadhaar_Analysis_Report.pdf")

if __name__ == "__main__":
    create_pdf()
