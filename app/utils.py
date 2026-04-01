import os
from fpdf import FPDF
from datetime import datetime
from flask import current_app

class ReportPDF(FPDF):
    # 1. We add a custom init to accept a dynamic title
    def __init__(self, report_title, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.report_title = report_title

    def header(self):
        # Dynamically find the logo in the static folder
        logo_path = os.path.join(current_app.root_path, 'static', 'logo.jpg')
        if os.path.exists(logo_path):
            self.image(logo_path, 10, 8, 25) 
        
        self.set_font('Arial', 'I', 9)
        self.cell(0, 5, '"Dissemination of Education for Propagation of Knowledge, Achievement & Culture"', 0, 1, 'C')
        
        self.set_font('Arial', 'B', 10)
        self.cell(0, 5, '- Shikshan Maharshi Dr. Bapuji Salunkhe', 0, 1, 'C')
        
        self.set_font('Arial', 'B', 11)
        self.cell(0, 5, "Shri Swami Vivekanand Shikshan Sanstha's", 0, 1, 'C')
        
        self.set_font('Arial', 'B', 16)
        self.set_text_color(180, 0, 0) # Red color
        self.cell(0, 8, 'Vivekanand College, Kolhapur', 0, 1, 'C')
        
        self.set_text_color(0, 0, 0)
        self.set_font('Arial', 'B', 12)
        self.cell(0, 6, '(Empowered Autonomous)', 0, 1, 'C')

        self.ln(8)
        # 2. It will now print whichever title we pass to it!
        self.set_font('Arial', 'B', 14)
        self.cell(0, 8, self.report_title, 0, 1, 'C') 
        self.ln(10) # Added nice spacing after the title

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'B', 10)
        self.cell(0, 10, '- End of Report -', 0, 0, 'C')


def generate_pdf(start_date, end_date, role, users):
    # Pass the Admin User Report title
    pdf = ReportPDF(report_title='System User Registration Report')
    pdf.add_page()

    start_str = start_date.strftime("%d-%m-%Y")
    end_str = end_date.strftime("%d-%m-%Y")
    current_date = datetime.now().strftime("%d-%m-%Y")
    
    pdf.set_font('Arial', 'B', 9)
    
    # Left and Right Data
    pdf.cell(100, 5, f'Role Class : {role.upper()}', 0, 0, 'L')
    pdf.cell(90, 5, f'To : {end_str}', 0, 1, 'R')
    
    pdf.cell(100, 5, f'From : {start_str}', 0, 1, 'L')
    pdf.cell(100, 5, f'Report Date : {current_date}', 0, 1, 'L')
    pdf.ln(8)

    # Table Headers
    pdf.set_font('Arial', 'B', 9)
    w = [15, 20, 50, 60, 20, 25] 
    headers = ['Sr.No', 'User ID', 'Username', 'Email', 'Role', 'Joined Date']

    for i in range(len(headers)):
        pdf.cell(w[i], 8, headers[i], border=1, align='C')
    pdf.ln()

    # Table Body
    pdf.set_font('Arial', '', 9)
    for index, user in enumerate(users, 1):
        pdf.cell(w[0], 8, str(index), border=1, align='C')
        pdf.cell(w[1], 8, str(user.id), border=1, align='C')
        pdf.cell(w[2], 8, user.username, border=1, align='L')
        pdf.cell(w[3], 8, user.email, border=1, align='L')
        pdf.cell(w[4], 8, user.role.capitalize(), border=1, align='C')
        
        joined = user.created_at.strftime("%d-%m-%Y") if user.created_at else "N/A"
        pdf.cell(w[5], 8, joined, border=1, align='C')
        pdf.ln()

    pdf.ln(5)
    pdf.set_font('Arial', 'B', 9)
    pdf.cell(0, 8, f'Total Users : {len(users)}', 0, 1, 'L')

    filepath = os.path.join(current_app.root_path, 'static', 'latest_report.pdf')
    pdf.output(filepath)
    return filepath


def generate_appointment_pdf(start_date, end_date, appointments):
    # Pass the Staff Appointment Report title
    pdf = ReportPDF(report_title='Service Appointments Report')
    pdf.add_page()

    start_str = start_date.strftime("%d-%m-%Y")
    end_str = end_date.strftime("%d-%m-%Y")
    current_date = datetime.now().strftime("%d-%m-%Y")
    
    pdf.set_font('Arial', 'B', 9)
    
    # Left and Right Data
    pdf.cell(100, 5, f'Report Type : All Appointments', 0, 0, 'L')
    pdf.cell(90, 5, f'To : {end_str}', 0, 1, 'R')
    
    pdf.cell(100, 5, f'From : {start_str}', 0, 1, 'L')
    pdf.cell(100, 5, f'Generated On : {current_date}', 0, 1, 'L')
    pdf.ln(8)

    # Table Headers for Appointments
    pdf.set_font('Arial', 'B', 9)
    w = [15, 20, 50, 40, 30, 35] 
    headers = ['Sr.No', 'Appt ID', 'Customer Name', 'Service Date', 'Status', 'Est. Cost (Rs)']

    for i in range(len(headers)):
        pdf.cell(w[i], 8, headers[i], border=1, align='C')
    pdf.ln()

    # Table Body
    pdf.set_font('Arial', '', 9)
    total_revenue = 0

    for index, appt in enumerate(appointments, 1):
        pdf.cell(w[0], 8, str(index), border=1, align='C')
        pdf.cell(w[1], 8, str(appt.id), border=1, align='C')
        pdf.cell(w[2], 8, appt.customer_name or appt.owner.username, border=1, align='L')
        pdf.cell(w[3], 8, appt.service_date.strftime("%d-%m-%Y"), border=1, align='C')
        pdf.cell(w[4], 8, appt.status, border=1, align='C')
        
        cost = appt.estimated_cost or 0
        if appt.status == "Completed":
            total_revenue += float(cost)
        
        pdf.cell(w[5], 8, f"{cost:.2f}", border=1, align='R')
        pdf.ln()

    pdf.ln(5)
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 8, f'Total Appointments : {len(appointments)}', 0, 1, 'L')
    pdf.cell(0, 8, f'Total Revenue from Completed Services : Rs {total_revenue:.2f}', 0, 1, 'L')

    filepath = os.path.join(current_app.root_path, 'static', 'appointments_report.pdf')
    pdf.output(filepath)
    return filepath


def generate_owner_history_pdf(start_date, end_date, appointments, owner_name):
    # Pass the Owner Report title
    pdf = ReportPDF(report_title='My Booking History Report')
    pdf.add_page()

    start_str = start_date.strftime("%d-%m-%Y")
    end_str = end_date.strftime("%d-%m-%Y")
    current_date = datetime.now().strftime("%d-%m-%Y")
    
    pdf.set_font('Arial', 'B', 9)
    
    # Left and Right Data
    pdf.cell(100, 5, f'Customer Name : {owner_name.capitalize()}', 0, 0, 'L')
    pdf.cell(90, 5, f'To : {end_str}', 0, 1, 'R')
    
    pdf.cell(100, 5, f'From : {start_str}', 0, 1, 'L')
    pdf.cell(100, 5, f'Generated On : {current_date}', 0, 1, 'L')
    pdf.ln(8)

    # Table Headers for Owner History
    pdf.set_font('Arial', 'B', 9)
    w = [15, 20, 30, 30, 65, 30] 
    headers = ['Sr.No', 'Appt ID', 'Date', 'Status', 'Staff Remark', 'Cost (Rs)']

    for i in range(len(headers)):
        pdf.cell(w[i], 8, headers[i], border=1, align='C')
    pdf.ln()

    # Table Body
    pdf.set_font('Arial', '', 9)
    total_spent = 0

    for index, appt in enumerate(appointments, 1):
        pdf.cell(w[0], 8, str(index), border=1, align='C')
        pdf.cell(w[1], 8, str(appt.id), border=1, align='C')
        pdf.cell(w[2], 8, appt.service_date.strftime("%d-%m-%Y"), border=1, align='C')
        pdf.cell(w[3], 8, appt.status, border=1, align='C')
        
        # Ensure long remarks don't break the table layout
        remark = appt.staff_remark if appt.staff_remark else "N/A"
        if len(remark) > 35:
            remark = remark[:32] + "..."
        pdf.cell(w[4], 8, remark, border=1, align='L')
        
        cost = appt.estimated_cost or 0
        if appt.status == "Completed":
            total_spent += float(cost)
        
        pdf.cell(w[5], 8, f"{cost:.2f}", border=1, align='R')
        pdf.ln()

    pdf.ln(5)
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 8, f'Total Appointments : {len(appointments)}', 0, 1, 'L')
    pdf.cell(0, 8, f'Total Amount Spent (Completed) : Rs {total_spent:.2f}', 0, 1, 'L')

    filepath = os.path.join(current_app.root_path, 'static', 'owner_history_report.pdf')
    pdf.output(filepath)
    return filepath