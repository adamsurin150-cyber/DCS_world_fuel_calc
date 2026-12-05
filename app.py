import streamlit as st

#page configuation
st.set_page_config(page_title='F-16 Fuel Planner', layout='wide')
st.title('F-16C Viper - DCS Fuel planner')
st.write('A realistic fuel and time calculation for your DCS world sorties')

st.write('---')

#layout
col1, col2 = st.columns(2)

with col1:
    st.header('1. Flight Parameters')
    cruise_speed = 
    st.number_input('Cruise Speed (Knots TAS):', min_value=250, max_value=600, value=450, steps=10)
    distance = st.number_input('Distance to Target (Nautical Miles - one way):', min_value=10, value=150, step=10)
    combat_time = st.number_input('Time on Target / Combat (Minutes):', min_value=0, value=10, steps=1 )

with col2:
    st.header('2. Loadout & Fuel')
    st.write('Select your external fuel tanks:')
    tank_config = st.selectbox(
        'Fuel Tanks:',
        ['None (Internal only)',
        'Centerline Tank', '2x Wing Tanks', 'Centerline + 2x Wing Tanks']
    ) 

    #Fuel capacities in lbs
    internal_fuel = 7162
    if tank_config == 'None (Internal only)':
        total_capacity = internal_fuel
    elif tank_config == 'Centerline Tank':
        total_capacity = internal_fuel + 2000
    elif tank_config == '2x Wing Tanks':
        total_capacity = internal_fuel + 5000
    else:
        total_capacity = internal_fuel + 7000

        st.info(f'Total Fuel Capacity: {total_capacity} lbs')

    st.write('---')

    #CAlculations
st.header('3. Mission Calculations')

#Fuel flow rates in lbs/minute
cruise_flow = 60
combat_flow = 200
