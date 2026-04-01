from flask import render_template, redirect, url_for, flash, request, send_file

from . import staff_bp
from ..decorators import role_required
from ..models import Appointment
from ..forms import StatusUpdateForm, DateReportForm
from ..utils import generate_appointment_pdf
from .. import db


@staff_bp.route("/dashboard")
@role_required("staff")
def staff_dashboard():
    pending = Appointment.query.filter_by(status="Pending").count()
    accepted = Appointment.query.filter_by(status="Accepted").count()
    in_progress = Appointment.query.filter_by(status="In Progress").count()
    completed = Appointment.query.filter_by(status="Completed").count()
    appointments = Appointment.query.order_by(Appointment.created_at.desc()).all()
    return render_template(
        "staff/dashboard.html",
        pending=pending,
        accepted=accepted,
        in_progress=in_progress,
        completed=completed,
        appointments=appointments,
    )


@staff_bp.route("/appointment/<int:appointment_id>/update", methods=["GET", "POST"])
@role_required("staff")
def update_appointment_status(appointment_id):
    appt = Appointment.query.get_or_404(appointment_id)
    form = StatusUpdateForm(obj=appt)
    if form.validate_on_submit():
        appt.status = form.status.data
        appt.staff_remark = form.staff_remark.data
        db.session.commit()
        flash("Appointment status updated.", "success")
        return redirect(url_for("staff.staff_dashboard"))
    return render_template("staff/update_status.html", form=form, appointment=appt)


@staff_bp.route("/reports", methods=["GET", "POST"])
@role_required("staff")
def staff_reports():
    form = DateReportForm()
    
    if form.validate_on_submit():
        start = form.start_date.data
        end = form.end_date.data
        
        # Query appointments where the service_date falls between the selected dates
        appointments = Appointment.query.filter(
            Appointment.service_date >= start,
            Appointment.service_date <= end
        ).order_by(Appointment.service_date.desc()).all()
        
        filepath = generate_appointment_pdf(start, end, appointments)
        return send_file(filepath, as_attachment=True, download_name="Appointments_Report.pdf")

    return render_template("staff/reports.html", form=form)