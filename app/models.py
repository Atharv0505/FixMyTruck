from datetime import datetime

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from . import db, login_manager


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="owner")
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    appointments = db.relationship("Appointment", backref="owner", lazy=True)

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def get_id(self):
        return str(self.id)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


class TruckBrand(db.Model):
    __tablename__ = "truck_brands"

    id = db.Column(db.Integer, primary_key=True)
    brand_name = db.Column(db.String(100), unique=True, nullable=False)

    models = db.relationship("TruckModel", backref="brand", lazy=True)


class TruckModel(db.Model):
    __tablename__ = "truck_models"

    id = db.Column(db.Integer, primary_key=True)
    brand_id = db.Column(db.Integer, db.ForeignKey("truck_brands.id"), nullable=False)
    model_name = db.Column(db.String(100), nullable=False)

    pricing = db.relationship("ServicePricing", backref="model", lazy=True)


class Service(db.Model):
    __tablename__ = "services"

    id = db.Column(db.Integer, primary_key=True)
    service_name = db.Column(db.String(120), nullable=False, unique=True)
    labor_charge = db.Column(db.Numeric(10, 2), nullable=False)
    service_type = db.Column(db.String(20), nullable=False, default="maintenance")

    pricing = db.relationship("ServicePricing", backref="service", lazy=True)
    parts = db.relationship("Part", backref="service", lazy=True)


class Part(db.Model):
    __tablename__ = "parts"

    id = db.Column(db.Integer, primary_key=True)
    service_id = db.Column(db.Integer, db.ForeignKey("services.id"), nullable=False)
    part_name = db.Column(db.String(120), nullable=False)
    price = db.Column(db.Numeric(10, 2), nullable=False)


class ServicePricing(db.Model):
    __tablename__ = "service_pricing"

    id = db.Column(db.Integer, primary_key=True)
    model_id = db.Column(db.Integer, db.ForeignKey("truck_models.id"), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey("services.id"), nullable=False)
    parts_cost = db.Column(db.Numeric(10, 2), nullable=False)


class Appointment(db.Model):
    __tablename__ = "appointments"

    id = db.Column(db.Integer, primary_key=True)
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    brand_id = db.Column(db.Integer, db.ForeignKey("truck_brands.id"), nullable=False)
    model_id = db.Column(db.Integer, db.ForeignKey("truck_models.id"), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey("services.id"), nullable=False)
    customer_name = db.Column(db.String(100))
    customer_phone = db.Column(db.String(20))
    customer_email = db.Column(db.String(120))
    service_date = db.Column(db.Date, nullable=False)
    service_time = db.Column(db.Time, nullable=False)
    location = db.Column(db.String(255), nullable=False)
    notes = db.Column(db.Text)
    estimated_cost = db.Column(db.Numeric(10, 2))
    status = db.Column(
        db.String(20),
        nullable=False,
        default="Pending",
    )
    staff_remark = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    brand = db.relationship("TruckBrand", lazy=True)
    model = db.relationship("TruckModel", lazy=True)
    service = db.relationship("Service", lazy=True)

