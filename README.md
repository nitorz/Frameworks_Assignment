# CORD-19 Research Papers Analysis

This project explores a sample of the CORD-19 dataset and builds a simple **Streamlit app**.

# 📊 CORD-19 Data Explorer

A beginner-friendly project analyzing the **CORD-19 metadata dataset** and building a simple **Streamlit app** for interactive exploration.  

This project demonstrates the **end-to-end data science workflow**:  
- Loading and cleaning real-world data  
- Performing basic analysis  
- Creating meaningful visualizations  
- Presenting results in a Streamlit web app  

---

## 📂 Dataset

We use the `metadata.csv` file from the [CORD-19 dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).  
To keep the workflow smooth, we work with a smaller sample (`metadata_sample.csv`).  

The dataset includes:  
- Paper titles and abstracts  
- Publication dates  
- Authors and journals  
- Source information  

---

## ⚙️ Installation

Clone the repo and install dependencies:

```bash
git clone https://github.com/YOUR_USERNAME/Frameworks_Assignment.git
cd Frameworks_Assignment
pip install -r requirements.txt

## 🔎 Features

- Data Cleaning

- Handle missing values

- Convert dates to datetime format

- Create new features (e.g., abstract word count)

- Analysis & Visualizations

- Publications by year

- Top publishing journals (interactive)

- Frequent words in paper titles (word cloud)

- Distribution of papers by source

- Streamlit App

- Interactive slider for selecting year range

- Dropdown/slider to choose top journals to display

- Dynamic charts embedded in app

## 📈 Findings

📈 The number of COVID-19 publications increased sharply in 2020 and peaked in 2021.

📰 Journals such as The Lancet and BMJ were among the top publishers.

🔑 Common words in titles included COVID-19, SARS-CoV-2, and infection, reflecting the dataset’s pandemic focus.

📊 Many entries lacked abstracts, showing the importance of handling missing data carefully.

## 💭 Reflection

- I learned how to use pandas for real-world data cleaning and exploration.

- Handling missing values was challenging but helped me understand data quality issues.

- I practiced creating visualizations with Matplotlib/Seaborn and learned how to customize them.

- I built my first Streamlit app, learning how to use interactive widgets like sliders and dropdowns.

- The dataset was large, so I used a sample for smoother performance.

- This project gave me confidence in the full data science pipeline: load → clean → analyze → visualize → present.