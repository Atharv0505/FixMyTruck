from flask import render_template, redirect, url_for, flash, request
from flask import send_file
from ..forms import DateReportForm
from ..utils import generate_pdf
from . import admin_bp
from ..decorators import role_required
from ..models import (
    User,
    TruckBrand,
    TruckModel,
    Service,
    ServicePricing,
    Appointment,
)
from ..forms import UserManagementForm
from .. import db


@admin_bp.route("/reports", methods=["GET", "POST"])
@role_required("admin")
def reports():
    # We use prefixes so Flask knows which form was submitted
    staff_form = DateReportForm(prefix="staff")
    owner_form = DateReportForm(prefix="owner")

    if staff_form.validate_on_submit() and staff_form.submit.data:
        start = staff_form.start_date.data
        end = staff_form.end_date.data
        users = User.query.filter(User.role == 'staff', User.created_at >= start, User.created_at <= end).all()
        filepath = generate_pdf(start, end, 'Staff', users)
        return send_file(filepath, as_attachment=True, download_name="Staff_Report.pdf")

    if owner_form.validate_on_submit() and owner_form.submit.data:
        start = owner_form.start_date.data
        end = owner_form.end_date.data
        users = User.query.filter(User.role == 'owner', User.created_at >= start, User.created_at <= end).all()
        filepath = generate_pdf(start, end, 'Truck Owners', users)
        return send_file(filepath, as_attachment=True, download_name="Owner_Report.pdf")

    return render_template("admin/reports.html", staff_form=staff_form, owner_form=owner_form)
    
@admin_bp.route("/dashboard")
@role_required("admin")
def admin_dashboard():
    total_users = User.query.count()
    total_owners = User.query.filter_by(role="owner").count()
    total_staff = User.query.filter_by(role="staff").count()
    total_appointments = Appointment.query.count()
    pending_requests = Appointment.query.filter_by(status="Pending").count()
    in_progress = Appointment.query.filter_by(status="In Progress").count()
    completed_services = Appointment.query.filter_by(status="Completed").count()

    # Revenue: sum of estimated_cost for all completed appointments
    completed = Appointment.query.filter_by(status="Completed").all()
    revenue = sum(float(a.estimated_cost or 0) for a in completed)

    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        total_owners=total_owners,
        total_staff=total_staff,
        total_appointments=total_appointments,
        pending_requests=pending_requests,
        in_progress=in_progress,
        completed_services=completed_services,
        revenue=revenue,
    )


@admin_bp.route("/users")
@role_required("admin")
def users_list():
    page = request.args.get("page", 1, type=int)
    pagination = User.query.order_by(User.created_at.desc()).paginate(
        page=page, per_page=10
    )
    return render_template("admin/users.html", pagination=pagination, users=pagination.items)


@admin_bp.route("/users/<int:user_id>/edit", methods=["GET", "POST"])
@role_required("admin")
def edit_user(user_id):
    user = User.query.get_or_404(user_id)
    form = UserManagementForm(obj=user)
    if form.validate_on_submit():
        user.is_active = form.is_active.data
        user.role = form.role.data
        db.session.commit()
        flash("User updated successfully.", "success")
        return redirect(url_for("admin.users_list"))
    return render_template("admin/edit_user.html", form=form, user=user)


@admin_bp.route("/brands", methods=["GET", "POST"])
@role_required("admin")
def manage_brands():
    if request.method == "POST":
        brand_name = request.form.get("brand_name", "").strip()
        if brand_name:
            if not TruckBrand.query.filter_by(brand_name=brand_name).first():
                db.session.add(TruckBrand(brand_name=brand_name))
                db.session.commit()
                flash("Brand added.", "success")
            else:
                flash("Brand already exists.", "warning")
        else:
            flash("Brand name is required.", "danger")
        return redirect(url_for("admin.manage_brands"))
    brands = TruckBrand.query.order_by(TruckBrand.brand_name).all()
    return render_template("admin/brands.html", brands=brands)


@admin_bp.route("/models", methods=["GET", "POST"])
@role_required("admin")
def manage_models():
    brands = TruckBrand.query.order_by(TruckBrand.brand_name).all()
    selected_brand_id = request.form.get("brand_id") or request.args.get("brand_id")
    if request.method == "POST":
        brand_id = request.form.get("brand_id", type=int)
        model_name = request.form.get("model_name", "").strip()
        if brand_id and model_name:
            db.session.add(TruckModel(brand_id=brand_id, model_name=model_name))
            db.session.commit()
            flash("Model added.", "success")
        else:
            flash("Brand and model name are required.", "danger")
        return redirect(url_for("admin.manage_models", brand_id=brand_id))

    models = []
    if selected_brand_id:
        models = (
            TruckModel.query.filter_by(brand_id=int(selected_brand_id))
            .order_by(TruckModel.model_name)
            .all()
        )
    return render_template(
        "admin/models.html",
        brands=brands,
        models=models,
        selected_brand_id=selected_brand_id,
    )


@admin_bp.route("/services", methods=["GET", "POST"])
@role_required("admin")
def manage_services():
    if request.method == "POST":
        name = request.form.get("service_name", "").strip()
        base_price = request.form.get("base_price", type=float)
        labor_charge = request.form.get("labor_charge", type=float)
        if name and base_price is not None and labor_charge is not None:
            db.session.add(
                Service(
                    service_name=name,
                    base_price=base_price,
                    labor_charge=labor_charge,
                )
            )
            db.session.commit()
            flash("Service added.", "success")
        else:
            flash("All fields are required.", "danger")
        return redirect(url_for("admin.manage_services"))

    services = Service.query.order_by(Service.service_name).all()
    return render_template("admin/services.html", services=services)


@admin_bp.route("/pricing", methods=["GET", "POST"])
@role_required("admin")
def manage_pricing():
    brands = TruckBrand.query.order_by(TruckBrand.brand_name).all()
    services = Service.query.order_by(Service.service_name).all()
    selected_brand_id = request.form.get("brand_id") or request.args.get("brand_id")
    models = []
    if selected_brand_id:
        models = (
            TruckModel.query.filter_by(brand_id=int(selected_brand_id))
            .order_by(TruckModel.model_name)
            .all()
        )

    if request.method == "POST":
        model_id = request.form.get("model_id", type=int)
        service_id = request.form.get("service_id", type=int)
        parts_cost = request.form.get("parts_cost", type=float)
        if model_id and service_id and parts_cost is not None:
            existing = ServicePricing.query.filter_by(
                model_id=model_id, service_id=service_id
            ).first()
            if existing:
                existing.parts_cost = parts_cost
            else:
                db.session.add(
                    ServicePricing(
                        model_id=model_id, service_id=service_id, parts_cost=parts_cost
                    )
                )
            db.session.commit()
            flash("Pricing saved.", "success")
        else:
            flash("All fields are required.", "danger")
        return redirect(url_for("admin.manage_pricing", brand_id=selected_brand_id))

    pricing_list = (
        db.session.query(ServicePricing, TruckModel, Service)
        .join(TruckModel, ServicePricing.model_id == TruckModel.id)
        .join(Service, ServicePricing.service_id == Service.id)
        .order_by(TruckModel.model_name, Service.service_name)
        .all()
    )
    return render_template(
        "admin/pricing.html",
        brands=brands,
        services=services,
        models=models,
        selected_brand_id=selected_brand_id,
        pricing_list=pricing_list,
    )


@admin_bp.route("/appointments")
@role_required("admin")
def all_appointments():
    page = request.args.get("page", 1, type=int)
    pagination = Appointment.query.order_by(Appointment.created_at.desc()).paginate(
        page=page, per_page=10
    )
    return render_template(
        "admin/appointments.html",
        pagination=pagination,
        appointments=pagination.items,
    )


@admin_bp.route("/appointment/<int:appointment_id>/override", methods=["GET", "POST"])
@role_required("admin")
def override_appointment_status(appointment_id):
    appt = Appointment.query.get_or_404(appointment_id)
    from ..forms import StatusUpdateForm

    form = StatusUpdateForm(obj=appt)
    if form.validate_on_submit():
        appt.status = form.status.data
        appt.staff_remark = form.staff_remark.data
        db.session.commit()
        flash("Appointment status overridden.", "success")
        return redirect(url_for("admin.all_appointments"))
    return render_template("admin/override_status.html", form=form, appointment=appt)

