
🍔 Smart Food Delivery Time Predictor

📖 About the Project

The Smart Food Delivery Time Predictor is an intelligent web application that estimates how long a food order will take to be delivered. The app is inspired by real-world platforms like Swiggy and Zomato, where the system automatically assigns the nearest restaurant and predicts delivery time based on distance, delivery partner details, and order type.

Instead of asking users to manually choose a pickup point, the app intelligently identifies the nearest restaurant that serves the selected type of food (Snack, Drinks, Meal, Buffet). This makes the prediction more realistic and closely aligned with how actual food delivery platforms operate.

The application focuses on intra-city delivery within Pune and provides a visual route map along with accurate time prediction using a machine learning model.


🎯 Purpose of the App

Food delivery time depends on multiple dynamic factors such as distance, delivery partner performance, vehicle type, and order category. This project aims to combine machine learning with geospatial analysis to create a smart system that predicts delivery time in a realistic and interactive way.

The main goal is to simulate real food delivery logistics and show how intelligent routing and prediction can improve delivery efficiency and customer experience.


🏗️ Project Structure
├── app.py                # Main Streamlit application
├── model.pkl             # Trained ML model
├── features.pkl          # Feature columns used for prediction
├── Dataset.csv           # Training dataset
└── README.md             # Project documentation


🧠 How the App Works
The workflow of the application follows a logical pipeline similar to modern food delivery services:

1. The user selects their delivery location within Pune.
2. The user chooses the type of order (Snack, Drinks, Meal, or Buffet).
3. The system filters restaurants that provide the selected type of food.
4. It calculates the distance between the user’s location and all eligible restaurants.
5. The nearest restaurant is automatically selected.
6. The route from restaurant to customer is displayed on an interactive map.
7. A trained machine learning model predicts the delivery time.
8. The dashboard shows predicted time, total distance, and average delivery speed.

This approach ensures that predictions are not only data-driven but also practically realistic.

🌟 Key Features
🔹 Intelligent Nearest Restaurant Selection

The app automatically finds the closest restaurant based on the selected order type and delivery location. This removes manual selection and simulates real logistics routing.
🔹 Machine Learning-Based Prediction

A regression model predicts delivery time using:

* Delivery partner age and rating
* Type of order
* Vehicle type
* Geographic coordinates
* Calculated delivery distance

🔹 Interactive Map Visualization

The application displays an interactive route map showing:

* Restaurant location
* Customer location
* Delivery path between them

This helps users clearly understand how distance affects delivery time.

🔹 Dataset-Aligned Food Categories

Restaurants are categorized according to the dataset labels:

* Snack
* Drinks
* Meal
* Buffet

This ensures consistency between model training data and real-time prediction logic.

🔹 Clean and Professional Dashboard UI

The app uses a dark-themed dashboard layout with:

* Two-column input design
* Highlight card showing nearest restaurant
* Visual metric cards for results
* Smooth and compact layout without gaps


🗺️ Real-World Relevance

This project reflects how modern food delivery platforms function internally. When a user places an order, the system automatically assigns the nearest available restaurant to reduce delivery time and optimize operational efficiency.

By implementing nearest-restaurant routing and distance-based prediction, this app demonstrates a simplified yet practical version of real delivery optimization systems used in the industry.

⚙️ Technologies Used

* Python – Core programming language
* Streamlit – Web app interface and dashboard
* Scikit-learn – Machine learning model for prediction
* Pandas & NumPy – Data preprocessing and feature handling
* Geopy – Distance calculation between locations
* Folium – Interactive map visualization

📊 Output Metrics

The application provides three important outputs:

* Predicted Delivery Time (in minutes)
* Total Distance between restaurant and customer (in kilometers)
* Estimated Delivery Speed (in km/h)

These metrics help analyze delivery efficiency and performance.

🏙️ Scope and Assumptions

The app currently focuses on major delivery areas within Pune. Restaurant hubs are predefined across the city to simulate realistic delivery coverage zones. The nearest restaurant is selected dynamically based on geographic distance and order category.

This localized approach helps maintain realistic predictions and reduces unnecessary complexity.

 🚀 Future Enhancements

Some potential improvements that can be added:

* Integration with real-time traffic data
* Dynamic restaurant availability
* Expansion to multiple cities
* Live GPS-based delivery tracking
* Cloud deployment for public access

🏁 Conclusion

The Smart Food Delivery Time Predictor is an end-to-end intelligent system that combines machine learning, geospatial analysis, and interactive visualization to estimate realistic delivery times. By automatically selecting the nearest restaurant and calculating optimal delivery distance, the app closely mimics real-world food delivery platforms and demonstrates how data-driven routing can enhance efficiency and user experience.

This project showcases practical application of machine learning in logistics and highlights the importance of combining predictive modeling with geographic optimization for real-time decision making.

👩‍💻 Author
Sakshi Ambali
Prasad Phalke 
Sameer Shedage