


import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import time

import io
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from modules.page_replacement import simulate_page_replacement
from modules.belady_anomaly import analyze_frames


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Virtual Memory Simulator",
    page_icon="🖥️",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------
def generate_pdf_report(result, algorithm, frame_count, reference_string):

    pdf_buffer = io.BytesIO()

    document = SimpleDocTemplate(
        pdf_buffer,
        pagesize=landscape(A4),
        rightMargin=30,
        leftMargin=30,
        topMargin=30,
        bottomMargin=30
    )

    styles = getSampleStyleSheet()
    content = []

    content.append(Paragraph(
        "VIRTUAL MEMORY MANAGEMENT SIMULATOR",
        styles["Title"]
    ))

    content.append(Spacer(1, 12))

    content.append(Paragraph(
        "Simulation Results Report",
        styles["Heading2"]
    ))

    content.append(Spacer(1, 12))

    content.append(Paragraph(
        f"Date Generated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
        styles["Normal"]
    ))

    content.append(Spacer(1, 12))

    summary_data = [
        ["Simulation Detail", "Value"],
        ["Algorithm", algorithm],
        ["Memory Frames", str(frame_count)],
        ["Page Reference String", ", ".join(map(str, reference_string))],
        ["Total Page Faults", str(result["faults"])],
        ["Total Page Hits", str(result["hits"])],
        ["Fault Rate", f"{result['fault_rate']:.2f}%"],
        ["Hit Rate", f"{result['hit_rate']:.2f}%"]
    ]

    summary_table = Table(summary_data, colWidths=[200, 500])

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365d")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold")
    ]))

    content.append(summary_table)
    content.append(Spacer(1, 25))

    content.append(Paragraph(
        "STEP-BY-STEP MEMORY HISTORY",
        styles["Heading2"]
    ))

    content.append(Spacer(1, 10))

    history_data = [
        ["Step", "Requested Page", "Memory Contents", "Status", "Replaced Page"]
    ]

    for step in result["history"]:
        history_data.append([
            str(step["step"]),
            str(step["page"]),
            str(step["frames"]),
            step["status"],
            str(step["victim"]) if step["victim"] is not None else "-"
        ])

    history_table = Table(
        history_data,
        colWidths=[45, 100, 200, 100, 100],
        repeatRows=1
    )

    history_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365d")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 7),
        ("ALIGN", (0, 0), (-1, -1), "CENTER")
    ]))

    content.append(history_table)

    document.build(content)

    pdf_buffer.seek(0)

    return pdf_buffer.getvalue()

st.markdown("""
<style>

/* Main Application Background *
.stApp {
    background-color: #f4f7fc;
    color: #1e293b;
}

/* Main Titles */
h1 {
    color: #17365d;
    font-weight: 800;
    letter-spacing: -1px;
}

h2, h3 {
    color: #17365d;
    font-weight: 700;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #102a43;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 4px 12px rgba(0,0,0,0.05);
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background-color: #17365d;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 10px 18px;
    font-weight: 600;
    transition: 0.3s;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #2563eb;
    color: white;
    border: none;
}

/* Data Tables */
[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 12px;
    padding: 8px;
}

/* Section Dividers */
hr {
    border-color: #dbe4f0;
}

/* Info and Success Messages */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Text Inputs */
.stTextInput input {
    border-radius: 8px;
}

/* Slider */
.stSlider {
    padding-top: 10px;
    padding-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)



# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🖥️ Virtual Memory Management Simulator")

st.markdown("""
Explore how operating systems manage memory using
different page replacement algorithms.

Compare FIFO, LRU and Optimal algorithms through
interactive simulations and visualizations.
""")

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("⚙️ Simulation Settings")

algorithm = st.sidebar.selectbox(
    "Select Page Replacement Algorithm",
    ["FIFO", "LRU", "OPTIMAL"]
)

frame_count = st.sidebar.slider(
    "Number of Memory Frames",
    min_value=1,
    max_value=10,
    value=3
)

reference_input = st.sidebar.text_input(
    "Page Reference String",
    "7,0,1,2,0,3,0,4,2,3,0,3,2"
)

run_simulation = st.sidebar.button(
    "▶ Run Simulation",
    use_container_width=True
)


# --------------------------------------------------
# INPUT PROCESSING
# --------------------------------------------------

def parse_reference_string(value):

    try:
        pages = [
            int(item.strip())
            for item in value.split(",")
            if item.strip()
        ]

        if not pages:
            raise ValueError

        return pages

    except ValueError:
        st.error(
            "Invalid reference string. "
            "Enter integers separated by commas."
        )
        return None


# --------------------------------------------------
# MAIN SIMULATION
# --------------------------------------------------

if run_simulation:

    reference_string = parse_reference_string(
        reference_input
    )

    if reference_string is not None:

        result = simulate_page_replacement(
            reference_string,
            frame_count,
            algorithm
        )

        st.session_state["result"] = result
        st.session_state["reference"] = reference_string
        st.session_state["algorithm"] = algorithm
        st.session_state["frames"] = frame_count


# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

if "result" in st.session_state:

    result = st.session_state["result"]

    reference = st.session_state["reference"]

    selected_algorithm = st.session_state["algorithm"]

    selected_frames = st.session_state["frames"]

    st.header("📊 Simulation Results")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Page Faults",
        result["faults"]
    )

    col2.metric(
        "Page Hits",
        result["hits"]
    )

    col3.metric(
        "Fault Rate",
        f"{result['fault_rate']:.2f}%"
    )

    col4.metric(
        "Hit Rate",
        f"{result['hit_rate']:.2f}%"
    )

    st.divider()

    st.subheader("📥 Export Simulation Results")

    export_data = []

    for step in result["history"]:
        export_data.append({
            "Algorithm": selected_algorithm,
            "Memory Frames": selected_frames,
            "Step": step["step"],
            "Requested Page": step["page"],
            "Memory Contents": str(step["frames"]),
            "Status": step["status"],
            "Replaced Page": step["victim"] if step["victim"] is not None else "-"
        })

    export_df = pd.DataFrame(export_data)

    csv_data = export_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Simulation Report (CSV)",
        data=csv_data,
        file_name="virtual_memory_simulation_report.csv",
        mime="text/csv",
        use_container_width=True
    )

    pdf_data = generate_pdf_report(
        result,
        selected_algorithm,
        selected_frames,
        reference
    )

    st.download_button(
        label="📄 Download Simulation Report (PDF)",
        data=pdf_data,
        file_name="virtual_memory_simulation_report.pdf",
        mime="application/pdf",
        use_container_width=True
    )

    st.divider()

    # ----------------------------------------------
    # FRAME-BY-FRAME VISUALIZATION
    # ----------------------------------------------

    st.divider()
    

    # ----------------------------------------------
    # ALGORITHM COMPARISON
    # ----------------------------------------------

    st.header("⚖️ Algorithm Comparison")

    comparison = []

    for algo in ["FIFO", "LRU", "OPTIMAL"]:

        data = simulate_page_replacement(
            reference,
            selected_frames,
            algo
        )

        comparison.append({
            "Algorithm": algo,
            "Page Faults": data["faults"],
            "Page Hits": data["hits"],
            "Fault Rate": f"{data['fault_rate']:.2f}%"
        })

    comparison_df = pd.DataFrame(comparison)

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )

    chart_df = comparison_df.set_index("Algorithm")

    st.bar_chart(
        chart_df[["Page Faults", "Page Hits"]]
    )

    st.divider()

    # ----------------------------------------------
    # BELADY'S ANOMALY DETECTION
    # ----------------------------------------------

    st.header("🔍 Belady's Anomaly Detection")

    frame_counts = list(
        range(1, max(6, selected_frames + 1) + 1)
    )

    analysis = analyze_frames(
        reference,
        frame_counts,
        selected_algorithm,
        simulate_page_replacement
    )

    anomaly_df = pd.DataFrame(
        analysis["results"]
    )

    st.subheader("Frame Count Analysis")

    st.dataframe(
        anomaly_df,
        use_container_width=True,
        hide_index=True
    )

    fig2, ax2 = plt.subplots(figsize=(10, 4))

    ax2.plot(
        anomaly_df["frames"],
        anomaly_df["faults"],
        marker="o"
    )

    ax2.set_title(
        f"{selected_algorithm}: Page Faults vs Memory Frames"
    )

    ax2.set_xlabel("Number of Frames")

    ax2.set_ylabel("Page Faults")

    ax2.grid(True)

    st.pyplot(fig2)

    plt.close(fig2)

    if analysis["anomaly_detected"]:

        st.warning(
            "⚠️ Belady's Anomaly detected! "
            "Increasing the number of frames increased "
            "the number of page faults."
        )

    else:

        st.success(
            "✅ No Belady's Anomaly detected "
            "for the selected reference string."
        )

else:

    st.info(
        "👈 Configure your simulation in the sidebar "
        "and click Run Simulation to begin."
    )

    st.markdown("""
    ### Available Algorithms

    **FIFO:** First In, First Out.

    **LRU:** Least Recently Used.

    **OPTIMAL:** Replaces the page that will not be
    used for the longest time in the future.
    """)

st.divider()

st.header("ℹ️ About This Project")

st.markdown("""
### Virtual Memory Management Simulator

The Virtual Memory Management Simulator is an educational
application designed to demonstrate how operating systems
manage memory using page replacement algorithms.

### 🎯 Project Objectives

- Understand virtual memory management.
- Demonstrate page replacement techniques.
- Compare the performance of different algorithms.
- Understand page faults, page hits and Belady's Anomaly.
- Visualize how memory frames change during execution.

### ⚙️ Page Replacement Algorithms

**1. FIFO (First In, First Out)**

Replaces the page that has been in memory the longest.

**2. LRU (Least Recently Used)**

Replaces the page that has not been used for the longest time.

**3. OPTIMAL**

Replaces the page that will not be needed for the longest time in the future.

### 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Matplotlib
- NumPy

### 🎓 Educational Purpose

This project demonstrates operating system memory management
concepts through interactive simulations, visualizations,
performance comparisons and downloadable reports.
""")