import streamlit as st
import math
import matplotlib.pyplot as plt

st.set_page_config(page_title="RaaS Ladle Optimizer", layout="wide")

st.title("RaaS – Ladle Energy Loss Optimizer")

st.sidebar.header("Input Parameters")

capacity = st.sidebar.number_input("Ladle Capacity (ton)", value=150.0)
diameter = st.sidebar.number_input("Inner Diameter (m)", value=3.2)
height = st.sidebar.number_input("Steel Height (m)", value=3.5)

T_hot = st.sidebar.number_input("Steel Temperature (°C)", value=1600.0)
T_amb = st.sidebar.number_input("Ambient Temperature (°C)", value=50.0)

holding_time = st.sidebar.number_input("Holding Time (hours)", value=0.75)
heats_per_day = st.sidebar.number_input("Heats per Day", value=20)
days_per_year = st.sidebar.number_input("Operating Days per Year", value=300)

electricity_price = st.sidebar.number_input("Electricity Price ($/kWh)", value=0.07)

st.sidebar.subheader("Layer Properties")

L1 = st.sidebar.number_input("Working Thickness (m)", value=0.2)
k1 = st.sidebar.number_input("Working k (W/mK)", value=2.5)

L2 = st.sidebar.number_input("Safety Thickness (m)", value=0.1)
k2 = st.sidebar.number_input("Safety k (W/mK)", value=1.6)

L3 = st.sidebar.number_input("Insulation Thickness (m)", value=0.05)
k3 = st.sidebar.number_input("Insulation k (W/mK)", value=0.8)

# Calculations
R_total = (L1/k1) + (L2/k2) + (L3/k3)
delta_T = T_hot - T_amb
q = delta_T / R_total

area = math.pi * diameter * height + math.pi * (diameter/2)**2

heat_loss_kw = (q * area) / 1000
energy_per_heat = heat_loss_kw * holding_time

mass_kg = capacity * 1000
Cp = 0.75

delta_temp = (energy_per_heat * 3600) / (mass_kg * Cp)

extra_kwh = delta_temp * capacity
cost_per_heat = extra_kwh * electricity_price
annual_cost = cost_per_heat * heats_per_day * days_per_year

col1, col2 = st.columns(2)

with col1:
    st.metric("Heat Loss (kW)", round(heat_loss_kw,1))
    st.metric("Temperature Drop per Heat (°C)", round(delta_temp,2))
    st.metric("Extra Electricity per Heat (kWh)", round(extra_kwh,1))

with col2:
    st.metric("Cost per Heat ($)", round(cost_per_heat,1))
    st.metric("Annual Energy Loss ($)", round(annual_cost,0))

st.subheader("Annual Cost Sensitivity vs Insulation k")

k_values = [0.4,0.5,0.6,0.7,0.8,0.9,1.0]
costs = []

for k in k_values:
    R = (L1/k1) + (L2/k2) + (L3/k)
    q_temp = delta_T / R
    heat_kw = (q_temp * area) / 1000
    energy = heat_kw * holding_time
    dT = (energy * 3600) / (mass_kg * Cp)
    extra = dT * capacity
    cost = extra * electricity_price * heats_per_day * days_per_year
    costs.append(cost)

fig, ax = plt.subplots()
ax.plot(k_values, costs)
ax.set_xlabel("Insulation k (W/mK)")
ax.set_ylabel("Annual Cost ($)")
st.pyplot(fig)
