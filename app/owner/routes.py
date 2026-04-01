from flask import render_template, redirect, url_for, flash, send_file
from flask_login import current_user

from . import owner_bp
from ..decorators import role_required
from ..models import Appointment
from ..forms import DateReportForm
from ..utils import generate_owner_history_pdf
from .. import db


@owner_bp.route("/dashboard")
@role_required("owner")
def owner_dashboard():
    upcoming = (
        Appointment.query.filter(
            Appointment.owner_id == current_user.id,
            Appointment.status.in_(["Pending", "Accepted", "In Progress"]),
        )
        .order_by(Appointment.service_date, Appointment.service_time)
        .all()
    )
    past = (
        Appointment.query.filter(
            Appointment.owner_id == current_user.id,
            Appointment.status.in_(["Completed", "Cancelled"]),
        )
        .order_by(Appointment.service_date.desc(), Appointment.service_time.desc())
        .all()
    )
    return render_template(
        "owner/dashboard.html",
        upcoming_appointments=upcoming,
        past_appointments=past,
    )


@owner_bp.route("/appointments")
@role_required("owner")
def appointments_list():
    appointments = (
        Appointment.query.filter_by(owner_id=current_user.id)
        .order_by(Appointment.created_at.desc())
        .all()
    )
    return render_template("owner/appointments.html", appointments=appointments)


@owner_bp.route("/appointment/<int:appointment_id>/cancel")
@role_required("owner")
def cancel_appointment(appointment_id):
    appt = Appointment.query.filter_by(
        id=appointment_id, owner_id=current_user.id
    ).first_or_404()
    if appt.status == "Pending":
        appt.status = "Cancelled"
        db.session.commit()
        flash("Appointment cancelled.", "info")
    else:
        flash("Only pending appointments can be cancelled.", "warning")
    return redirect(url_for("owner.owner_dashboard"))


@owner_bp.route("/reports", methods=["GET", "POST"])
@role_required("owner")
def owner_reports():
    form = DateReportForm()
    
    if form.validate_on_submit():
        start = form.start_date.data
        end = form.end_date.data
        
        # Query ONLY the logged-in owner's appointments between the dates
        appointments = Appointment.query.filter(
            Appointment.owner_id == current_user.id,
            Appointment.service_date >= start,
            Appointment.service_date <= end
        ).order_by(Appointment.service_date.desc()).all()
        
        filepath = generate_owner_history_pdf(start, end, appointments, current_user.username)
        return send_file(filepath, as_attachment=True, download_name="My_Booking_History.pdf")

    return render_template("owner/reports.html", form=form)