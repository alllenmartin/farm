
from core import db
from datetime import datetime

class Region(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)


class Farmer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    phone_number = db.Column(db.String(20), unique=True, nullable=False)
    region_id = db.Column(db.Integer, db.ForeignKey('region.id'))


class Tractor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tractor_code = db.Column(db.String(50), unique=True)
    status = db.Column(db.String(20), default="available")


class TractorRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('farmer.id'), nullable=False)
    region_id = db.Column(db.Integer, db.ForeignKey("region.id"), nullable=False)
    purpose = db.Column(db.String(20))  # ploughing / harvesting
    requested_date = db.Column(db.Date)
    status = db.Column(db.String(20), default="pending")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    region = db.relationship("Region")
