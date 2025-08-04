# Task 1 - Data Cleaning and Preprocessing

## 📁 Dataset Used:
**Medical Appointment No Shows Dataset**  
- [Kaggle Link](https://www.kaggle.com/datasets/joniarroba/noshowappointments)  
- Rows: 110,527  
- Columns: 14  
- File: `noshow.csv` (original), `noshow_cleaned.csv` (cleaned)

---

## 🔧 Cleaning Steps Applied:
1. Removed duplicate rows  
2. Renamed column names to lowercase and underscores  
3. Converted scheduled and appointment dates to datetime  
4. Standardized Gender column (F/M)  
5. Converted `no_show` to boolean (`Yes` → True, `No` → False)  
6. Removed rows with negative age  
7. Converted data types as needed (e.g., `sms_received` to integer)

---


| File | Description |
|------|-------------|
| `task.py` | Python script for cleaning |
| `noshow.csv` | Original Kaggle dataset |
| `noshow_cleaned.csv` | Cleaned data |
| `README.md` | Task summary and documentation |

---


Cleaned data saved successfully and ready for analysis/modeling.
