from app.models.booking import Booking
def save_booking(db,booking_data):
    booking=Booking(
        name=booking_data["name"],
        email=booking_data["email"],
        interview_date=booking_data["date"],
        interview_time=booking_data["time"]
    )
    db.add(booking)
    db.commit()
    return booking