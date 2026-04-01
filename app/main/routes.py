from decimal import Decimal

from flask import render_template, redirect, url_for, flash, request, session
from flask_login import current_user, login_required

from . import main_bp
from .. import db
from ..forms import ServiceCalculatorForm, AppointmentForm
from ..models import TruckBrand, TruckModel, Service, ServicePricing, Appointment, Part


@main_bp.route("/")
def index():
    return render_template("main/index.html")


@main_bp.route("/service-calculator", methods=["GET", "POST"])
def service_calculator():
    form = ServiceCalculatorForm()
    brands = TruckBrand.query.order_by(TruckBrand.brand_name).all()
    form.brand.choices = [(b.id, b.brand_name) for b in brands]

    services = Service.query.order_by(Service.service_name).all()
    form.service_type.choices = [(s.id, s.service_name) for s in services]

    result = None
    parts = []
    selected_service = None

    # Default brand (first in list) on GET
    if request.method == "GET" and brands:
        form.brand.data = form.brand.choices[0][0]

    # Always rebuild model choices based on current brand selection
    if form.brand.data:
        models = TruckModel.query.filter_by(brand_id=form.brand.data).order_by(
            TruckModel.model_name
        )
        form.model.choices = [(m.id, m.model_name) for m in models]
    else:
        form.model.choices = []

    if request.method == "POST":
        action = request.form.get("action", "")

        # Brand or service change: reload models/parts only (no calculation)
        if action in ("change_brand", "change_service"):
            pass
        elif action == "submit" and form.validate_on_submit():
            selected_service = Service.query.get(form.service_type.data)
            if not selected_service:
                flash("Selected service not found.", "warning")
            else:
                labor = Decimal(selected_service.labor_charge)

                if selected_service.service_type == "maintenance":
                    total = labor
                    result = {
                        "service_name": selected_service.service_name,
                        "labor_charge": labor,
                        "parts": [],
                        "total": total,
                    }
                else:
                    # repair: include selected parts
                    part_ids = [int(pid) for pid in request.form.getlist("parts")]
                    selected_parts = []
                    parts_total = Decimal("0.00")
                    if part_ids:
                        db_parts = Part.query.filter(Part.id.in_(part_ids)).all()
                        for p in db_parts:
                            price = Decimal(p.price)
                            selected_parts.append({"name": p.part_name, "price": price})
                            parts_total += price

                    total = labor + parts_total
                    result = {
                        "service_name": selected_service.service_name,
                        "labor_charge": labor,
                        "parts": selected_parts,
                        "total": total,
                    }

    # After handling POST/GET, ensure parts reflect current selected service
    if form.service_type.data:
        selected_service = Service.query.get(form.service_type.data)
        if selected_service and selected_service.service_type == "repair":
            parts = (
                Part.query.filter_by(service_id=selected_service.id)
                .order_by(Part.part_name)
                .all()
            )

    return render_template(
        "main/service_calculator.html",
        form=form,
        result=result,
        brands=brands,
        parts=parts,
    )


@main_bp.route("/book-service", methods=["GET", "POST"])
@login_required
def book_service():
    form = AppointmentForm()
    brands = TruckBrand.query.order_by(TruckBrand.brand_name).all()
    services = Service.query.order_by(Service.service_name).all()
    form.brand.choices = [(b.id, b.brand_name) for b in brands]
    form.service_type.choices = [(s.id, s.service_name) for s in services]
    parts = []

    # Default brand on GET
    if request.method == "GET" and brands:
        form.brand.data = form.brand.choices[0][0]

    # Always rebuild model choices based on current brand selection
    if form.brand.data:
        models = TruckModel.query.filter_by(brand_id=form.brand.data).order_by(
            TruckModel.model_name
        )
        form.model.choices = [(m.id, m.model_name) for m in models]
    else:
        form.model.choices = []

    if request.method == "POST":
        action = request.form.get("action", "")

        if action in ("change_brand", "change_service"):
            # Just update dependent fields; handled by logic below
            pass
        elif action == "submit" and form.validate_on_submit():
            selected_service = Service.query.get(form.service_type.data)
            if not selected_service:
                flash("Selected service not found.", "warning")
            else:
                labor = Decimal(selected_service.labor_charge)

                if selected_service.service_type == "maintenance":
                    total = labor
                else:
                    part_ids = [int(pid) for pid in request.form.getlist("parts")]
                    parts_total = Decimal("0.00")
                    if part_ids:
                        db_parts = Part.query.filter(Part.id.in_(part_ids)).all()
                        for p in db_parts:
                            parts_total += Decimal(p.price)
                    total = labor + parts_total

                appt = Appointment(
                    owner_id=current_user.id,
                    brand_id=form.brand.data,
                    model_id=form.model.data,
                    service_id=form.service_type.data,
                    customer_name=form.name.data,
                    customer_phone=form.phone.data,
                    customer_email=form.email.data,
                    service_date=form.preferred_date.data,
                    service_time=form.preferred_time.data,
                    location=form.location.data,
                    notes=form.notes.data,
                    estimated_cost=total,
                    status="Pending",
                )
                db.session.add(appt)
                db.session.commit()
                flash(
                    f"Service appointment booked successfully. Estimated cost: ₹ {total}",
                    "success",
                )
                return redirect(url_for("owner.owner_dashboard"))

    # After handling POST/GET, load parts for current selected service
    if form.service_type.data:
        selected_service = Service.query.get(form.service_type.data)
        if selected_service and selected_service.service_type == "repair":
            parts = (
                Part.query.filter_by(service_id=selected_service.id)
                .order_by(Part.part_name)
                .all()
            )

    return render_template(
        "main/book_service.html",
        form=form,
        brands=brands,
        parts=parts,
    )

