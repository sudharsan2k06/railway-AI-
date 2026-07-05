"""
trains_database.py
Mock railway database — 10 sample Indian trains.
In production this would be replaced by a real Indian Railways API
(e.g. IRCTC partner API / NTES) or a proper SQL database.
"""

TRAINS = [
    {
        "train_number": "12621",
        "train_name": "Tamil Nadu Express",
        "source": "Chennai Central",
        "destination": "New Delhi",
        "departure_time": "22:00",
        "arrival_time": "07:15",
        "platform": "3",
        "days_of_operation": "Daily",
        "classes": ["1A", "2A", "3A", "SL"],
    },
    {
        "train_number": "12609",
        "train_name": "Chennai Central - Bangalore City Superfast Express",
        "source": "Chennai Central",
        "destination": "Bangalore City",
        "departure_time": "06:00",
        "arrival_time": "11:30",
        "platform": "5",
        "days_of_operation": "Daily",
        "classes": ["CC", "2A", "3A"],
    },
    {
        "train_number": "12007",
        "train_name": "Shatabdi Express",
        "source": "Chennai Central",
        "destination": "Mysuru",
        "departure_time": "06:00",
        "arrival_time": "13:15",
        "platform": "2",
        "days_of_operation": "Daily except Wednesday",
        "classes": ["CC", "EC"],
    },
    {
        "train_number": "12841",
        "train_name": "Coromandel Express",
        "source": "Howrah",
        "destination": "Chennai Central",
        "departure_time": "14:50",
        "arrival_time": "17:15",
        "platform": "4",
        "days_of_operation": "Daily",
        "classes": ["1A", "2A", "3A", "SL"],
    },
    {
        "train_number": "16031",
        "train_name": "Andaman Express",
        "source": "Chennai Central",
        "destination": "Jammu Tawi",
        "departure_time": "08:15",
        "arrival_time": "11:20",
        "platform": "1",
        "days_of_operation": "Tue, Thu, Sat",
        "classes": ["2A", "3A", "SL"],
    },
    {
        "train_number": "12163",
        "train_name": "Chennai Central - Lokmanya Tilak Terminus Express",
        "source": "Chennai Central",
        "destination": "Lokmanya Tilak Terminus",
        "departure_time": "20:15",
        "arrival_time": "20:30",
        "platform": "6",
        "days_of_operation": "Daily",
        "classes": ["1A", "2A", "3A", "SL"],
    },
    {
        "train_number": "12269",
        "train_name": "Chennai Central - Hazrat Nizamuddin Duronto Express",
        "source": "Chennai Central",
        "destination": "Hazrat Nizamuddin",
        "departure_time": "20:40",
        "arrival_time": "20:15",
        "platform": "3",
        "days_of_operation": "Mon, Thu",
        "classes": ["1A", "2A", "3A"],
    },
    {
        "train_number": "12639",
        "train_name": "Brindavan Express",
        "source": "Chennai Central",
        "destination": "KSR Bengaluru",
        "departure_time": "07:50",
        "arrival_time": "13:00",
        "platform": "8",
        "days_of_operation": "Daily",
        "classes": ["CC", "2S"],
    },
    {
        "train_number": "12605",
        "train_name": "Chennai Central - Madurai Superfast Express",
        "source": "Chennai Central",
        "destination": "Madurai",
        "departure_time": "22:20",
        "arrival_time": "05:45",
        "platform": "9",
        "days_of_operation": "Daily",
        "classes": ["2A", "3A", "SL"],
    },
    {
        "train_number": "22625",
        "train_name": "Chennai Central - Tirunelveli SF Express",
        "source": "Chennai Central",
        "destination": "Tirunelveli",
        "departure_time": "17:15",
        "arrival_time": "05:15",
        "platform": "7",
        "days_of_operation": "Daily",
        "classes": ["1A", "2A", "3A", "SL"],
    },
]


def get_all_trains():
    """Return the full mock train database."""
    return TRAINS


def get_train_by_number(train_number: str):
    """Return a single train dict matching the train number, or None."""
    for train in TRAINS:
        if train["train_number"] == train_number:
            return train
    return None
