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
    cruise_speed = st.slider('Cruise Speed (Knots TAS):', min_value=250, max_value=600, value=450, step=10)
    distance = st.slider('Distance to Target (Nautical Miles - one way):', min_value=10, max_value=500, value=150, step=10)
    combat_time = st.slider('Time on Target / Combat (Minutes):', min_value=0, max_value=60, value=10, step=1 )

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

#distance to target (one way)
transit_time = (distance / cruise_speed) * 60

#total flight time 
total_time = (transit_time * 2) + combat_time

#fuel calculations
transit_fuel_burn = (transit_time * 2) * cruise_flow
combat_fuel_burn = combat_time * combat_flow
total_fuel_burned = transit_fuel_burn + combat_fuel_burn

#Remaining fuel
remaining_fuel = total_capacity - total_fuel_burned

#bingo - limit of fuel until return 
bingo_fuel = 1500

#metrics
c1, c2, c3 = st.columns(3)
c1.metric('Total Flight Time',
f'{total_time:.0f} min')
c2.metric('Total Fuel Burned',
f'{total_fuel_burned:.0f} lbs')
c3.metric('Remaining Fuel',
f'{remaining_fuel:.0f} lbs')

st.write('---')

#results
st.header('4. Flight Status')

if remaining_fuel < 0:
    st.error('You will run out of fuel befor you return to base!!!')
    st.write(f'You are short by **{abs(remaining_fuel):.0f} lbs**')
elif remaining_fuel < bingo_fuel:
    st.warning('You will hit bingo fuel!!!')
    st.write(f'Fuel at bingo: **{remaining_fuel:.0f} lbs** (Reserve is {bingo_fuel} lbs)')
else:
    st.success('You will have enough fuel to complete the mission and return')

    #fuel progress bar
    fuel_percentage = max(0.0, min(1.0,
remaining_fuel / total_capacity))
    st.write('Remaining Fuel:')
    st.progress(fuel_percentage)

#lil. tip
st.info('Little tip: Remember that afterburner (AB) burns up to 40,000+ lbs/hr if you use it while you are at low altitute')

st.write('---')
st.write('Build for DCS World. Safe flying!')

