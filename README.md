# Healthcare Data Analysis using Hadoop MapReduce

## 📌 Project Overview
The healthcare industry generates a large volume of data every day. Analyzing this data is essential to identify patterns, improve decision-making, and enhance patient care.

This project uses the Hadoop MapReduce framework to process healthcare data and extract meaningful insights such as disease-wise patient count and average age of patients.

---

## 🎯 Problem Statement
The objective of this project is to efficiently analyze large-scale healthcare data using Hadoop MapReduce. The project focuses on:
- Identifying the number of patients suffering from different diseases
- Calculating the average age of patients for each disease
- Demonstrating the use of Big Data technologies in healthcare analytics

---

## 📊 Dataset Description
The dataset used in this project is a healthcare dataset collected from Kaggle.

After preprocessing, the dataset contains the following fields:
- **patientId** – Unique ID of each patient
- **age** – Age of the patient
- **disease** – Type of disease diagnosed

### Sample Dataset:
patientId,age,disease  
1,45,Diabetes  
2,30,Hypertension  
3,60,Heart Disease  

---

## ⚙️ Technologies Used
- Hadoop (HDFS, MapReduce)
- Python
- Linux
- Cloudera
- Hive

---

## 🏗️ Project Architecture
User → HDFS → MapReduce → Output

---

## 🔄 Data Flow
Raw Data → HDFS → Mapper → Shuffle & Sort → Reducer → Final Output

---

## 💻 Working Explanation

### Mapper
- Reads input dataset line by line
- Extracts disease and age
- Emits key-value pairs:  
  **(disease, age)**

### Reducer
- Receives grouped data by disease
- Calculates:
  - Total number of patients
  - Average age
- Outputs final aggregated results

---

## ▶️ Steps to Run

1. Upload dataset to HDFS  
2. Run Mapper  
3. Run Reducer  
4. Collect output  

Local testing command:
cat dataset.csv | python mapper.py | sort | python reducer.py

---

## 📈 Sample Output
Diabetes    Count:3    AvgAge:30  
Hypertension    Count:2    AvgAge:42.5  
Heart Disease    Count:2    AvgAge:55  

---

## 🤖 Use of Generative AI
Generative AI tools were used in this project for:
- Code generation
- Debugging
- Logic building
- Understanding Hadoop concepts

### Benefits:
- Faster development
- Reduced errors
- Better understanding of implementation

---

## 📌 Conclusion
This project demonstrates how Hadoop MapReduce can be used to process and analyze large healthcare datasets efficiently. It highlights the importance of Big Data technologies in extracting valuable insights from real-world data.