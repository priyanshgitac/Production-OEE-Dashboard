# 📊 Production Line OEE Dashboard

A Python-based manufacturing analytics project that calculates and visualizes **Overall Equipment Effectiveness (OEE)** using production line data. The dashboard automates OEE computation, generates machine-wise performance insights, and exports reports for analysis.

---

## 🚀 Features

- Calculate **Availability**, **Performance**, **Quality**, and **Overall Equipment Effectiveness (OEE)**.
- Analyze production data for multiple machines.
- Generate machine-wise comparison charts.
- Identify the best and worst performing machines.
- Export the calculated report as a CSV file.

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib

---

## 📂 Project Structure

```
Production-OEE-Dashboard/
│
├── data/
│   ├── production_data.csv
│   └── oee_report.csv
│
├── images/
│   ├── availability.png
│   ├── performance.png
│   ├── quality.png
│   └── oee.png
│
├── src/
│   ├── main.py
│   ├── oee.py
│   └── visualization.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📈 OEE Formula

```
OEE = Availability × Performance × Quality
```

Where:

- **Availability** = Operating Time / Planned Production Time
- **Performance** = (Ideal Cycle Time × Total Produced) / Operating Time
- **Quality** = Good Produced / Total Produced

---

## ▶️ How to Run

1. Clone the repository

```bash
git clone https://github.com/priyanshgitac/Production-OEE-Dashboard.git
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the project

```bash
cd src
python main.py
```

---

## 📊 Output

The project generates:

- Machine-wise OEE report
- Best and worst performing machine
- Plant performance summary
- CSV report (`oee_report.csv`)
- Comparison charts for:
  - Availability
  - Performance
  - Quality
  - OEE

---

## 💡 Future Improvements

- Interactive dashboard using Streamlit
- Real-time production data integration
- Predictive maintenance using machine learning
- Live KPI monitoring

---

## 👨‍💻 Author

**Priyansh Thakre**

Mechanical Engineering (Minor in Computer Science)  
MANIT Bhopal