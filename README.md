# 🌍 GDP Analytics Tool

A Python-based **GDP Analytics Application** that allows you to analyze GDP data from 2020–2025. It provides insights such as year-to-year growth of a country, compound annual growth rate (CAGR), world GDP growth trends, and supports visualization using Matplotlib.

---

## 🚀 Features
- 📊 **View GDP Data**
  - View all countries' GDP values.
  - Search and view GDP of a specific country.
- 🧮 **Statistical Analysis**
  - Average GDP of a country.
  - Maximum and Minimum GDP.
  - Standard Deviation of GDP values.
- 📈 **Growth Analysis**
  - Year-to-Year GDP growth of a country.
  - CAGR (Compound Annual Growth Rate).
  - World GDP growth trend across years.
- 🎨 **Visualization (extendable)**
  - Plot year-to-year growth and world growth trends using Matplotlib.
- 🗂 **Handles CSV Data**
  - Reads GDP values from a `GDP.csv` file.
  - Uses `NumPy` for numeric operations.

---

## 🛠 Requirements
Make sure you have the following installed:
- Python 3.9+  
- NumPy  
- Matplotlib  

Install dependencies with:
pip install numpy matplotlib

📂 File Structure:

GDP-Analytics-Tool/
│── GDP.csv                # Your dataset (country name + GDP values for 2020–2025)
│── gdp_analysis.py        # Main Python code
│── README.md              # Project Documentation

📌 Usage:
Clone the repository:

git clone https://github.com/your-username/GDP-Analytics-Tool.git
cd GDP-Analytics-Tool

Place your GDP.csv file in the project folder.
Example format:

Country,2020,2021,2022,2023,2024,2025
Pakistan,278.2,324.4,355.2,392.1,423.8,448.0
India,2875.1,3170.5,3401.1,3667.5,3890.2,4105.6
...

Run the script:

python gdp_analysis.py


Use the interactive menu:

==== MAIN MENU ====
1: View GDP
2: Statistical Analysis
3: Growth Analysis
4: Visualization
5: Exit

📊 Example Outputs
Year-to-Year Growth
Growth of Pakistan from 2020–2021 is 16.00%
Growth of Pakistan from 2021–2022 is 7.57%
Best Growth Year: 16.00%
Worst Growth Year: 7.57%
CAGR

CAGR of Pakistan is 6.03%
World Growth
Growth of World from 2020–2021 is 14.00%
Growth of World from 2021–2022 is 4.19%...

🎯 Future Improvements
Add more advanced visualizations (bar charts, line graphs, dashboards).
Export analysis reports to CSV/Excel/PDF.
Add forecasting (predict future GDP using ML).

👨‍💻 Author

Developed by SYED HASEEB SHAH
📩 Contact: codginsheep17@gmail.com
🌐 GitHub: codingsheep17
🎯 LinkedIn: syedhaseebshah19
