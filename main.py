import streamlit as st

st.set_page_config(page_title="Carpool Cost Splitter 🚗", page_icon="🚗", layout="centered")

st.title("🚗 Carpool / Ride Share Cost Splitter")
st.write("Easily split ride costs among friends based on distance traveled and fuel costs.")

# --- Input Section ---
st.header("Enter Ride Details")

col1, col2 = st.columns(2)
with col1:
    total_distance = st.number_input("Total Distance (km)", min_value=1.0, step=0.5)
    fuel_price = st.number_input("Fuel Price (per litre)", min_value=1.0, step=0.5)
with col2:
    mileage = st.number_input("Vehicle Mileage (km/litre)", min_value=1.0, step=0.5)
    num_passengers = st.number_input("Number of Passengers", min_value=1, step=1)

st.markdown("---")

# --- Passenger Details ---
st.header("Passenger Details")
st.write("Enter how many km each passenger traveled (must be ≤ total distance).")

passenger_distances = []
for i in range(int(num_passengers)):
    dist = st.number_input(f"Passenger {i+1} distance (km)", min_value=0.0, max_value=total_distance, step=0.5)
    passenger_distances.append(dist)

# --- Calculation ---
if st.button("💰 Calculate Cost Split"):
    total_fuel_needed = total_distance / mileage
    total_cost = total_fuel_needed * fuel_price

    # Calculate cost per km
    cost_per_km = total_cost / total_distance if total_distance > 0 else 0

    # Split based on distance traveled
    passenger_costs = [round(d * cost_per_km, 2) for d in passenger_distances]

    st.subheader("📊 Cost Breakdown")
    for i, cost in enumerate(passenger_costs, 1):
        st.write(f"Passenger {i}: ₹{cost}")

    st.success(f"✅ Total Ride Cost: ₹{round(total_cost,2)}")

    # Show chart
    st.bar_chart(passenger_costs)
