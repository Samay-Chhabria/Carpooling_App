from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from sqlalchemy import func
from datetime import datetime, timedelta
from app.db.models.ride_request import RideRequest
from app.db.models.ride import Ride
from app.db.models.ride_history import RideHistory


def create_ride_request(db: Session, ride_id: int, rider_id: int,
                        joining_stop: str, ending_stop: str, message: str = None ) -> RideRequest:
    db_request = RideRequest(ride_id=ride_id, rider_id=rider_id, message=message,
                             joining_stop=joining_stop, ending_stop=ending_stop)
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

def get_ride_requests(db: Session, ride_id: int) -> List[RideRequest]:
    return db.query(RideRequest).filter(RideRequest.ride_id == ride_id, RideRequest.status == 'pending').all()

def get_ride_accepted_requests(db: Session, ride_id: int) -> List[RideRequest]:
    return db.query(RideRequest).filter(RideRequest.ride_id == ride_id, RideRequest.status == 'accepted').all()

def get_user_ride_requests(db: Session, user_id: int) -> List[RideRequest]:
    current_time = datetime.now()
    print(f"Current Time: {current_time}")
    six_hours_before = current_time - timedelta(hours=6)
    six_hours_after = current_time + timedelta(hours=6)
    
    return db.query(RideRequest)\
        .join(Ride, RideRequest.ride_id == Ride.id)\
        .filter(
            RideRequest.rider_id == user_id,
            Ride.start_time >= six_hours_before,
            Ride.start_time <= six_hours_after,
            Ride.status == 'active'
        )\
        .all()

def get_driver_ride_requests(db: Session, driver_id: int) -> List[RideRequest]:
    """Get all ride requests for rides owned by the driver"""
    ride_requests = (db.query(RideRequest)
            .join(Ride, RideRequest.ride_id == Ride.id)
            .options(
                joinedload(RideRequest.rider),
                joinedload(RideRequest.ride).joinedload(Ride.driver),
                joinedload(RideRequest.ride).joinedload(Ride.car)
            )
            .filter(Ride.driver_id == driver_id, Ride.status == 'active')
            .order_by(RideRequest.requested_at.desc())
            .all())
    
    for request in ride_requests:
        # Count rides taken by the rider
        rides_taken = db.query(RideHistory).filter(
            RideHistory.user_id == request.rider_id
        ).count()
        
        # Calculate average rating if rider has taken rides
        if rides_taken > 0:
            avg_rating = db.query(
                func.avg(func.coalesce(RideHistory.rating_received, 5))
            ).filter(
                RideHistory.user_id == request.rider_id,
                RideHistory.role == 'rider'
            ).scalar() or 0
            request.rider.rating = round(float(avg_rating), 1)
        else:
            request.rider.rating = 0.0
        
        request.rider.rides_taken = rides_taken
    
    return ride_requests

def update_ride_request_status(db: Session, request_id: int, status: str) -> Optional[RideRequest]:
    # CONCURRENCY FIX: Use SELECT FOR UPDATE to prevent race conditions
    # when multiple operations try to update the same request simultaneously
    db_request = db.query(RideRequest).filter(RideRequest.id == request_id).with_for_update().first()
    if not db_request:
        return None
    
    # CONCURRENCY FIX: Add status validation to prevent invalid state transitions
    valid_transitions = {
        'pending': ['accepted', 'rejected'],
        'accepted': ['rejected'],  # Allow rejection after acceptance
        'rejected': []  # Terminal state
    }
    
    current_status = db_request.status
    if current_status not in valid_transitions or status not in valid_transitions.get(current_status, []):
        # Invalid state transition - return the request without updating
        return db_request
    
    db_request.status = status
    db.commit()
    db.refresh(db_request)
    return db_request

def user_already_requested(db: Session, ride_id: int, user_id: int) -> bool:
    return db.query(RideRequest).filter(
        RideRequest.ride_id == ride_id,
        RideRequest.rider_id == user_id
    ).first() is not None

def get_existing_request_time(db: Session, ride_id: int, user_id: int) -> str:
    """
    Returns the ISO formatted datetime string of when the user previously requested this ride
    """
    existing_request = db.query(RideRequest).filter(
        RideRequest.ride_id == ride_id,
        RideRequest.rider_id == user_id
    ).first()

    if existing_request:
        return existing_request.requested_at.isoformat()
    return None