import streamlit as st
import pickle
import pandas as pd
from geopy.distance import geodesic
import folium
from streamlit_folium import st_folium

# Set page configuration
st.set_page_config(page_title="Smart Food Delivery Predictor", page_icon="🍔", layout="wide")

# Custom CSS for styling
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background-color: #0e1117;
}

[data-testid="stVerticalBlock"] > div {
    background-color: transparent;
}

.title-text {
    text-align: center;
    font-size: 60px;
    font-weight: 800;
    color: #ffffff;
    margin-top: 10px;
    margin-bottom: 25px;
}

.section-card {
    background: #1c1f26;
    padding: 22px;
    border-radius: 18px;
    border: 2px solid #ff4b4b;
    box-shadow: 0px 6px 18px rgba(0,0,0,0.4);
    margin-bottom: 20px;
    color: white;
}

.highlight-card {
    background: linear-gradient(135deg, #ff4b4b, #ff9a9e);
    padding: 18px;
    border-radius: 16px;
    color: black;
    text-align: center;
    font-size: 20px;
    font-weight: bold;
    margin-bottom: 20px;
}

.metric-card {
    background: linear-gradient(135deg, #00c6ff, #0072ff);
    padding: 22px;
    border-radius: 18px;
    text-align: center;
    color: white;
    font-weight: bold;
}

.stButton>button {
    background: linear-gradient(135deg, #ff4b4b, #ff9a9e);
    color: black;
    font-size: 18px;
    border-radius: 12px;
    padding: 10px 30px;
    border: none;
}
.stButton>button:hover {
    background: linear-gradient(135deg, #ff9a9e, #ff4b4b);
    color: black;
}

label {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# Load Model & Features
model = pickle.load(open("model.pkl", "rb"))
feature_columns = pickle.load(open("features.pkl", "rb"))

# Delivery Location Coordinates (Pune)
pune_locations = {
    "Shivajinagar": (18.5308, 73.8475),
    "Hinjewadi": (18.5912, 73.7389),
    "Wakad": (18.6074, 73.7596),
    "Baner": (18.5590, 73.7868),
    "Aundh": (18.5600, 73.8070),
    "Kothrud": (18.5074, 73.8077),
    "Hadapsar": (18.5089, 73.9260),
    "Kharadi": (18.5510, 73.9440),
    "Viman Nagar": (18.5679, 73.9143),
    "Koregaon Park": (18.5362, 73.8940),
    "Swargate": (18.5018, 73.8636),
    "Bibwewadi": (18.4763, 73.8720),
    "Pimple Saudagar": (18.6008, 73.7980),
    "Chinchwad": (18.6278, 73.7813),
    "Nigdi": (18.6510, 73.7700)
}

# Expand with more locations as needed
restaurants = {
    "Snack": {
        "Cafe Goodluck Shivajinagar": (18.5308, 73.8475),
        "Vaishali FC Road": (18.5204, 73.8410),
        "Irani Cafe Baner": (18.5590, 73.7868),
        "Tea Trails Aundh": (18.5600, 73.8070),
        "Cafe Peter Kothrud": (18.5074, 73.8077)
    },
    "Drinks": {
        "Starbucks Koregaon Park": (18.5362, 73.8940),
        "Chai Point Hinjewadi": (18.5912, 73.7389),
        "Third Wave Coffee Viman Nagar": (18.5679, 73.9143),
        "Chaayos Wakad": (18.6074, 73.7596)
    },
    "Meal": {
        "Maratha Samrat Camp": (18.5196, 73.8780),
        "Barbeque Nation Kalyani Nagar": (18.5483, 73.9030),
        "Absolute Barbecues Baner": (18.5590, 73.7868),
        "Mainland China Hadapsar": (18.5089, 73.9260),
        "Biryani By Kilo Kharadi": (18.5510, 73.9440),
        "Sukanta Veg Swargate": (18.5018, 73.8636)
    },
    "Buffet": {
        "JW Marriott SB Road": (18.5310, 73.8387),
        "The Orchid Hotel Balewadi": (18.5750, 73.7680),
        "Radisson Blu Kalyani Nagar": (18.5483, 73.9030),
        "Hyatt Regency Viman Nagar": (18.5679, 73.9143)
    }
}

# Function to find nearest restaurant
def find_nearest_restaurant(user_loc, restaurant_dict):
    min_dist = float("inf")
    nearest_name = None
    nearest_coords = None

    for name, coords in restaurant_dict.items():
        dist = geodesic(user_loc, coords).km
        if dist < min_dist:
            min_dist = dist
            nearest_name = name
            nearest_coords = coords

    return nearest_name, nearest_coords, min_dist

# Header
st.markdown("<div class='title-text'>🍔 Smart Food Delivery Time Predictor</div>", unsafe_allow_html=True)

# Input Section
st.markdown("<div class='section-card'>", unsafe_allow_html=True)
st.subheader("📍 Delivery & Order Details")

col1, col2 = st.columns(2)

with col1:
    delivery_place = st.selectbox("Delivery Location (Pune)", list(pune_locations.keys()))
    order_type = st.selectbox("Type of Order", ["Snack", "Drinks", "Meal", "Buffet"])

with col2:
    age = st.number_input("Delivery Person Age", 18, 60, 25)
    rating = st.slider("Delivery Person Rating ⭐", 0.0, 5.0, 4.0)
    vehicle_type = st.selectbox("Vehicle Type", ["Bike", "Scooter", "Car", "Motorcycle"])

st.markdown("</div>", unsafe_allow_html=True)

# Calculate distance and find nearest restaurant
delivery_lat, delivery_lon = pune_locations[delivery_place]
user_location = (delivery_lat, delivery_lon)

filtered_restaurants = restaurants[order_type]
nearest_restaurant, restaurant_coords, distance_km = find_nearest_restaurant(
    user_location, filtered_restaurants
)

restaurant_lat, restaurant_lon = restaurant_coords

# Highlight nearest restaurant
st.markdown(
    f"<div class='highlight-card'>🍽️ Nearest Restaurant: {nearest_restaurant}</div>",
    unsafe_allow_html=True
)

# Map Visualization
st.markdown("<div class='section-card'>", unsafe_allow_html=True)
st.subheader("🗺️ Delivery Route Map")

center_lat = (restaurant_lat + delivery_lat) / 2
center_lon = (restaurant_lon + delivery_lon) / 2

m = folium.Map(location=[center_lat, center_lon], zoom_start=13)

folium.Marker([restaurant_lat, restaurant_lon],
              tooltip=f"Restaurant: {nearest_restaurant}",
              icon=folium.Icon(color="green")).add_to(m)

folium.Marker([delivery_lat, delivery_lon],
              tooltip=f"Customer: {delivery_place}",
              icon=folium.Icon(color="red")).add_to(m)

folium.PolyLine([[restaurant_lat, restaurant_lon], [delivery_lat, delivery_lon]],
                color="cyan", weight=4).add_to(m)

st_folium(m, height=450, width=900)
st.markdown("</div>", unsafe_allow_html=True)

#prediction section
if st.button("🚀 Predict Delivery Time"):

    input_dict = {
        "Delivery_person_Age": age,
        "Delivery_person_Ratings": rating,
        "Restaurant_latitude": restaurant_lat,
        "Restaurant_longitude": restaurant_lon,
        "Delivery_location_latitude": delivery_lat,
        "Delivery_location_longitude": delivery_lon,
        "distance_km": distance_km
    }

    for col in feature_columns:
        if col not in input_dict:
            input_dict[col] = 0

    input_dict[f"Type_of_order_{order_type}"] = 1
    input_dict[f"Type_of_vehicle_{vehicle_type}"] = 1

    input_df = pd.DataFrame([input_dict])[feature_columns]
    predicted_time = model.predict(input_df)[0]
    speed = distance_km / (predicted_time / 60 + 1e-5)

    st.subheader("📊 Prediction Dashboard")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"<div class='metric-card'>⏱️ Delivery Time<br><h2>{predicted_time:.2f} mins</h2></div>", unsafe_allow_html=True)
    with c2:
        st.markdown(f"<div class='metric-card'>📏 Distance<br><h2>{distance_km:.2f} km</h2></div>", unsafe_allow_html=True)
    with c3:
        st.markdown(f"<div class='metric-card'>⚡ Avg Speed<br><h2>{speed:.2f} km/h</h2></div>", unsafe_allow_html=True)
