from app import create_app, db
from app.models import User, TruckBrand, TruckModel, Service, ServicePricing, Part


def seed():
    app = create_app()
    with app.app_context():
        db.create_all()

        if not User.query.filter_by(username="admin").first():
            admin = User(
                username="admin",
                email="admin@example.com",
                role="admin",
                is_active=True,
            )
            admin.set_password("admin123")
            db.session.add(admin)

        if not User.query.filter_by(username="staff").first():
            staff = User(
                username="staff",
                email="staff@example.com",
                role="staff",
                is_active=True,
            )
            staff.set_password("staff123")
            db.session.add(staff)

        if not User.query.filter_by(username="owner").first():
            owner = User(
                username="owner",
                email="owner@example.com",
                role="owner",
                is_active=True,
            )
            owner.set_password("owner123")
            db.session.add(owner)

        # Sample brands, models, services
        tata = TruckBrand.query.filter_by(brand_name="Tata").first()
        if not tata:
            tata = TruckBrand(brand_name="Tata")
            db.session.add(tata)

        ashok = TruckBrand.query.filter_by(brand_name="Ashok Leyland").first()
        if not ashok:
            ashok = TruckBrand(brand_name="Ashok Leyland")
            db.session.add(ashok)

        db.session.flush()

        tata_model = TruckModel.query.filter_by(model_name="Tata 407").first()
        if not tata_model:
            tata_model = TruckModel(brand_id=tata.id, model_name="Tata 407")
            db.session.add(tata_model)

        ashok_model = TruckModel.query.filter_by(model_name="Ecomet 1212").first()
        if not ashok_model:
            ashok_model = TruckModel(brand_id=ashok.id, model_name="Ecomet 1212")
            db.session.add(ashok_model)

        basic_service = Service.query.filter_by(service_name="Basic Service").first()
        if not basic_service:
            basic_service = Service(
                service_name="Periodic Maintenance Service",
                labor_charge=800.00,
                service_type="maintenance",
            )
            db.session.add(basic_service)

        major_service = Service.query.filter_by(service_name="Major Service").first()
        if not major_service:
            major_service = Service(
                service_name="Repair Parts Service",
                labor_charge=1500.00,
                service_type="repair",
            )
            db.session.add(major_service)

        db.session.flush()

        if not ServicePricing.query.filter_by(
            model_id=tata_model.id, service_id=basic_service.id
        ).first():
            db.session.add(
                ServicePricing(
                    model_id=tata_model.id, service_id=basic_service.id, parts_cost=1200
                )
            )
        if not ServicePricing.query.filter_by(
            model_id=ashok_model.id, service_id=basic_service.id
        ).first():
            db.session.add(
                ServicePricing(
                    model_id=ashok_model.id,
                    service_id=basic_service.id,
                    parts_cost=1500,
                )
            )

        # Sample parts for repair service
        if major_service.id:
            sample_parts = [
                ("Oil Filter", 500.00),
                ("Fuel Pump", 3500.00),
                ("Air Filter", 700.00),
            ]
            existing_parts = {p.part_name for p in Part.query.filter_by(service_id=major_service.id).all()}
            for name, price in sample_parts:
                if name not in existing_parts:
                    db.session.add(
                        Part(service_id=major_service.id, part_name=name, price=price)
                    )

        db.session.commit()
        print("Database seeded successfully.")


if __name__ == "__main__":
    seed()

