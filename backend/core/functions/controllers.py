
from flask import request, Response
from core import db
from .models import Farmer, TractorRequest,Region
from .utils import get_region_by_ussd
from datetime import datetime


def ussd():
    text = request.form.get("text", "")
    phone = request.form.get("phoneNumber")

    parts = text.split("*") if text else []

    # =========================
    # BACK OPTION
    # =========================
    if parts and parts[-1] == "0":
        return response("""
        CON Welcome to Rice Tractor Service
        1. Request Tractor
        2. Check Request Status
        3. Help
        4. Exit
        """)

    # =========================
    # LEVEL 0
    # =========================
    if text == "":
        return response("""
        CON Welcome to Rice Tractor Service
        1. Request Tractor
        2. Check Request Status
        3. Help
        4. Exit
        """)

    # =========================
    # OPTION 1: REQUEST TRACTOR
    # =========================
    if parts[0] == "1":

        if len(parts) == 1:
            return response("""
            CON Select Tractor Purpose
            1. Ploughing
            2. Harvesting
            0. Back
            """)

        if len(parts) == 2:
            return response("""
            CON Select Your Region
            1. Oriamatera
            2. Oware
            3. Abuogo
            0. Back
            """)

        if len(parts) == 3:
            return response("""
            CON Enter Preferred Date
            Format: DDMMYYYY
            """)

        # =========================
        # CONFIRM
        # =========================
        if len(parts) == 4:
            try:
                date = datetime.strptime(parts[3], "%d%m%Y").date()
            except ValueError:
                return response("""
                CON Invalid date format.
                Use DDMMYYYY
                """)

            purpose = "Ploughing" if parts[1] == "1" else "Harvesting"

            region_map = {"1": "Oriamatera", "2": "Oware", "3": "Abuogo"}
            region_name = region_map.get(parts[2])

            return response(f"""
            CON Confirm Request
            Purpose: {purpose}
            Region: {region_name}
            Date: {date}

            1. Confirm
            2. Cancel
            """)

        # =========================
        # SAVE REQUEST (STRICT RULE)
        # =========================
        if len(parts) == 5 and parts[4] == "1":

            purpose = "ploughing" if parts[1] == "1" else "harvesting"

            region = get_region_by_ussd(parts[2])
            if not region:
                return response("END Invalid region selected.")

            try:
                date = datetime.strptime(parts[3], "%d%m%Y").date()
            except ValueError:
                return response("END Invalid date format.")

            # Get or create farmer
            farmer = Farmer.query.filter_by(phone_number=phone).first()
            if not farmer:
                farmer = Farmer(phone_number=phone)
                db.session.add(farmer)
                db.session.commit()

            # 🔒 DOUBLE BOOKING PREVENTION
            existing = TractorRequest.query.filter(
                TractorRequest.farmer_id == farmer.id,
                TractorRequest.region_id == region.id,
                TractorRequest.requested_date == date,
                TractorRequest.purpose == purpose,
                TractorRequest.status.in_(["pending", "approved"])
            ).first()

            if existing:
                return response("""
                END You already have a tractor request
                for this region, date and purpose.
                """)

            # ✅ SAVE
            req = TractorRequest(
                farmer_id=farmer.id,
                region_id=region.id,
                purpose=purpose,
                requested_date=date,
                status="pending"
            )

            db.session.add(req)
            db.session.commit()

            return response("""
            END Request Submitted Successfully.
            You will receive an SMS once approved.
            """)

        if len(parts) == 5 and parts[4] == "2":
            return response("END Request Cancelled")

    # =========================
    # OPTION 2: CHECK STATUS
    # =========================
    if parts[0] == "2":
        farmer = Farmer.query.filter_by(phone_number=phone).first()

        if not farmer:
            return response("END No request found for your number.")

        req = (
            TractorRequest.query
            .filter_by(farmer_id=farmer.id)
            .order_by(TractorRequest.id.desc())
            .first()
        )

        if not req:
            return response("END You have not made any tractor request yet.")

        region = Region.query.get(req.region_id)

        return response(f"""
        END Request Status
        Purpose: {req.purpose.capitalize()}
        Region: {region.name}
        Date: {req.requested_date}
        Status: {req.status.capitalize()}
        """)

    # =========================
    # HELP
    # =========================
    if parts[0] == "3":
        return response("""
        END Dial *XXX#
        Select Request Tractor
        Choose Purpose & Region
        Enter Date
        Confirm Request
        """)

    return response("END Invalid option")


def response(text):
    return Response(text.strip(), mimetype="text/plain")