\# Virtual Memory Management Simulator



An interactive educational application for understanding virtual memory management and page replacement algorithms.



\## 1. Project Overview



The Virtual Memory Management Simulator demonstrates how operating systems manage memory through page replacement algorithms.



It allows users to simulate memory allocation, observe page faults and page hits, compare algorithm performance, and visualize how pages move through memory frames.



\## 2. Features



\- Simulation of FIFO (First In, First Out).

\- Simulation of LRU (Least Recently Used).

\- Simulation of OPTIMAL page replacement.

\- Calculation of page faults and page hits.

\- Calculation of fault rates and hit rates.

\- Interactive memory frame visualization.

\- Step-by-step simulation.

\- Automatic simulation animation.

\- Performance charts.

\- Comparison of page replacement algorithms.

\- Belady's Anomaly detection.

\- CSV report export.

\- PDF report generation.

\- Interactive Streamlit dashboard.



\## 3. Technologies Used



\- Python

\- Streamlit

\- Pandas

\- Matplotlib

\- NumPy

\- ReportLab

\- Pytest



\## 4. Project Structure



```text

OS-Virtual-Memory-Simulator/

│

├── app.py

├── requirements.txt

├── README.md

│

├── modules/

│   ├── page\_replacement.py

│   └── belady\_anomaly.py

│

└── tests/

&#x20;   ├── test\_page\_replacement.py

&#x20;   └── test\_belady.py

```



\## 5. Installation



\### Requirements



\- Python installed on your computer.

\- Internet connection for installing dependencies.



\### Step 1: Open the project directory



```cmd

cd /d D:\\OS-Virtual-Memory-Simulator\\OS-Virtual-Memory-Simulator

```



\### Step 2: Install dependencies



```cmd

.venv\\Scripts\\python.exe -m pip install -r requirements.txt

```



\## 6. Running the Application



From the project directory, run:



```cmd

.venv\\Scripts\\python.exe -m streamlit run app.py

```



Open the local address displayed in the terminal, normally:



```text

http://localhost:8501

```



\## 7. How to Use the Simulator



1\. Open the application in your browser.

2\. Select a page replacement algorithm.

3\. Choose the number of memory frames.

4\. Enter a page reference string.

5\. Run the simulation.

6\. Examine the page faults, page hits and performance statistics.

7\. Use the step-by-step visualization to observe memory changes.

8\. Compare the algorithms.

9\. Examine Belady's Anomaly analysis.

10\. Download the simulation results as CSV or PDF reports.



\## 8. Page Replacement Algorithms



\### FIFO — First In, First Out



Replaces the page that has been in memory the longest.



\### LRU — Least Recently Used



Replaces the page that has not been used for the longest time.



\### OPTIMAL



Replaces the page whose next use is farthest in the future, or which will not be used again.



\## 9. Belady's Anomaly



Belady's Anomaly is a phenomenon in which increasing the number of memory frames can sometimes increase the number of page faults.



The simulator provides an analysis to help users observe and understand this phenomenon.



\## 10. Testing



The project includes automated tests for page replacement algorithms and Belady's Anomaly analysis.



Run the tests using:



```cmd

.venv\\Scripts\\python.exe -m pytest -v

```



\## 11. Educational Purpose



This project is designed to help students understand operating system memory management concepts through practical simulations and interactive visualizations.



It provides a practical demonstration of how different page replacement algorithms behave under different memory configurations and page reference strings.

