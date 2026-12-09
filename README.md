# F-16C Viper - DCS World Fuel Planner

-A streamlit web application designed for DCS World to calculate 'Realistic' fuel requirements for the flight time and bingo fuel for the F-16C Viper.
# Description
This project is quite practical tool for planning how much fuel you will roughfly need for your sortie, (Really annoing when you run out of fluel and have to land in a field),  you choose your flight parameters with a slider then you choose how many fuel tanks you want to carry then you will get the ressults and under it is a declaration if you will make the flight / hit bingo or wont make it with either a proggress bar showing your remaining fuel or just a text with you are short by ... .

# Screenshot 
<img width="1535" height="773" alt="image" src="https://github.com/user-attachments/assets/4a89b5f3-82b1-4682-a995-0be2795d6d8c" />
<img width="1535" height="773" alt="Snímka obrazovky 2026-12-09 191405" src="https://github.com/user-attachments/assets/c4ef2f28-90f5-4391-8a04-21194ad9a5d5" />


# Features 
- You can choose how many fuel tanks you want to carry (center, 2x wings and both together and without)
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
  4. Run the app in your terminal : py -m streamlit run app.py

  # Help
  - Local run: If you get a 'Streamlit not found' error, enesure python is installed and try using python -m streamlit run app.py
  - Web app: If the cloufare page appears blank, just try refreshing the page
      
