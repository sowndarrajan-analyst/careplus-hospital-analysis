from retrieve import feedback,visits
import data_cleaning
import pandas as pd

# time duration(minutes)
visits['waiting_time'] = (visits['consultation_start'] - visits['arrival_time']).dt.total_seconds() / 60
visits['consultation_duration'] = (visits['discharge_time'] - visits['consultation_start']).dt.total_seconds() / 60
visits['total_visit_duration'] = (visits['discharge_time'] - visits['arrival_time']).dt.total_seconds() / 60

# date fields
visits['visit_month'] = visits['visit_date'].dt.month_name()
visits['day_of_week'] = visits['visit_date'].dt.day_name()
visits['weekend'] = visits['visit_date'].dt.dayofweek >=5


# arrival hours & time slot
visits['arrival_hour'] = visits['arrival_time'].dt.hour

def get_time_slot(arrival_hour):
    if pd.isnull(arrival_hour):
        return None
    elif arrival_hour < 12:
        return "Morning"
    elif arrival_hour >=12 and arrival_hour < 17:
        return "Afternoon"
    else:
        return "Evening"
visits['time_slot'] = visits['arrival_hour'].apply(get_time_slot)


# rating category
def get_rating_category(rating):
    if pd.isnull(rating):
        return None
    elif rating <= 2:
        return "Low"
    elif rating == 3:
        return "Neutral"
    else:
        return "High"
feedback['rating_category'] = feedback['rating'].apply(get_rating_category)