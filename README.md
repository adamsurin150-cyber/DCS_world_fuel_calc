# F-16C Viper - DCS World Fuel Planner

-A Streamlit web application designed for DCS World to calculate 'Realistic' fuel requirements for the flight time and bingo fuel for the F-16C Viper.
# Description
This project is quite practical tool for planning how much fuel you will roughfly need for your sortie, (Really annoing when you run out of fuel and have to land in a field), you choose your flight parameters with a slider then you choose how many fuel tanks you want to carry then you will get the ressults and under it is a declaration if you will make the flight / hit bingo or won't make it with either a progress bar showing your remaining fuel or just a text with you are short by ... .

# Screenshot 
<img width="1535" height="773" alt="Snímka obrazovky 2026-12-09 191405" src="https://github.com/user-attachments/assets/c4ef2f28-90f5-4391-8a04-21194ad9a5d5" />
<img width="1535" height="816" alt="Snímka obrazovky 2026-12-06 203212" src="https://github.com/user-attachments/assets/0d3a309b-3974-4fde-95f1-844913df0674" />
<img width="860" height="538" alt="image" src="https://github.com/user-attachments/assets/d7292e9b-fbec-4acd-8e2d-1449ffca3103" />
F-16C Viper from DCS ↑↑↑

# Features 
- You can choose how many fuel tanks you want to carry (center, 2x wings and both together or none)
- Calculates transit fuel, combat fuel and total flight time
- Bingo fuel warnings

# Live demo: https://d1489ada.f-16-fuel-calc.pages.dev 

# Dependencies 
- Python 3.8 or higher
- Streamlit (for running locally)
- Any modern web browser (Chrome, Brave, ...) to view the live Cloudfare version


  # How to run locally
  1. Clone this repository to your computer
  2. Open your terminal in the project folder
  3. Install the required library: py -m install streamlit
  4. Run the app in your terminal : py -m pip streamlit run app.py

  # Help
  - Local run: If you get a 'Streamlit not found' error, enesure python is installed and try using python -m streamlit run app.py
  - Web app: If the Cloufare page appears blank, just try refreshing the page

  # License
  This project is licensed under the MIT License - see the LICENSE file for details
      
