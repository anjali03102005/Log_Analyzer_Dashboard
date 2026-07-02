# dashboard.py
# used for displaying lo analysis result as web dashboard

import streamlit as st
import sys
import os
import plotly.express as px

sys.path.append(os.path.dirname(__file__))

from analyzer import analyze_log_file

# --Page configuration--
st.set_page_config(
    page_title = "Log Analyzer Dashboard",
    page_icon = "📊",
    layout = "wide"
)
# --Title--
st.title("LOG ANALYZER DASHBOARD")
st.write("Analyze your log files and detect errors and warnings instantly")
st.markdown("---")

# --Sidebar--
st.sidebar.title("Controls")
st.sidebar.markdown("---")
st.sidebar.write("**Upload your own log file:**")

uploaded_file = st.sidebar.file_uploader(
    "Choose a .log or .txt file",
    type = ["log", "txt"]
    
)
st.sidebar.markdown("---")
st.sidebar.write("**Or use default log files:**")
st.sidebar.write("• logs/app.log")
st.sidebar.write("• logs/server.log")
st.sidebar.write("• logs/database.log")

# --Log Files to Analyze--
# ── Analysis — Two Modes ───────────────────────

if uploaded_file is not None:
    # ══ MODE 2: USER UPLOADED A FILE ══════════════

    st.subheader(f"📄 Analyzing: {uploaded_file.name}")

    # Read uploaded file content
    # Read uploaded file content safely
    try:
        content = uploaded_file.read().decode("utf-8")
        lines   = content.splitlines()
    except UnicodeDecodeError:
        st.error("❌ This doesn't look like a valid text/log file. Please upload a .log or .txt file.")
        st.stop()

    if len(lines) == 0:
        st.warning("⚠️ The uploaded file is empty.")
        st.stop()

    # Analyze line by line
    error_count   = 0
    warning_count = 0
    total_lines   = 0
    error_log     = []
    warning_log   = []

    for line in lines:
        line = line.strip()
        if line == "":
            continue

        total_lines += 1

        try:
            from parser import parse_line
            date, time, level, message = parse_line(line)

            if level == "ERROR":
                error_count += 1
                error_log.append({
                    "date"    : date,
                    "time"    : time,
                    "level"   : level,
                    "message" : message
                })
            elif level == "WARNING":
                warning_count += 1
                warning_log.append({
                    "date"    : date,
                    "time"    : time,
                    "level"   : level,
                    "message" : message
                })

        except Exception:
            continue   # skip lines that don't match log format

    # ── Show Results for Uploaded File ────────────
    st.subheader("📊 Summary")
    c1, c2, c3 = st.columns(3)
    c1.metric("📄 Total Lines",    total_lines)
    c2.metric("🔴 Errors Found",   error_count)
    c3.metric("🟡 Warnings Found", warning_count)

    st.markdown("---")

    # Status
    st.subheader("🚦 System Status")
    if error_count == 0:
        st.success("✅ System healthy!")
    elif error_count <= 5:
        st.warning("🟡 Minor issues detected.")
    elif error_count <= 10:
        st.warning("🟠 Moderate issues. Investigate soon.")
    else:
        st.error("🔴 CRITICAL. Immediate action required!")

    st.markdown("---")

    # Charts for uploaded file
    st.subheader("📊 Visual Analysis")

    # Pie chart
    total_info = total_lines - error_count - warning_count
    pie_data   = {
        "Level" : ["ERROR",       "WARNING",       "INFO"],
        "Count" : [error_count,   warning_count,   total_info]
    }
    fig_pie = px.pie(
        pie_data,
        names  = "Level",
        values = "Count",
        color  = "Level",
        hole   = 0.5,
        color_discrete_map = {
            "ERROR"   : "#FF4B4B",
            "WARNING" : "#FFA500",
            "INFO"    : "#4B9EFF"
        },
        title = f"Log Level Distribution — {uploaded_file.name}"
    )
    st.plotly_chart(fig_pie, use_container_width=True)

    st.markdown("---")

    # Error details
    st.subheader("🔴 Error Details")
    if error_log:
        st.dataframe(error_log, use_container_width=True)
    else:
        st.success("No errors found!")

    # Warning details
    st.subheader("🟡 Warning Details")
    if warning_log:
        st.dataframe(warning_log, use_container_width=True)
    else:
        st.success("No warnings found!")

else:
    # ══ MODE 1: DEFAULT FILES ══════════════════════
    log_files = [
        "logs/app.log",
        "logs/server.log",
        "logs/database.log"
    ]

    # -- Analyze all files --
    all_lines = 0
    all_errors = 0
    all_warnings = 0
    all_error_logs = []
    all_warning_logs = []

    for file_name in log_files:
        lines, errors, warnings, error_log, warning_log = analyze_log_file(file_name)
        all_lines += lines
        all_errors += errors
        all_warnings += warnings
        all_error_logs += error_log
        all_warning_logs += warning_log

    #--Summary Cards--
    st.subheader("Summary")
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Lines", all_lines)
    col2.metric("Total Errors", all_errors)
    col3.metric("Total Warnings", all_warnings)
    col4.metric("Files Scanned", len(log_files))

    st.markdown("---")

    # --Severity Banner --
    st.subheader("System Status")

    if all_errors == 0:
        st.success("All systems healthy!")
    elif all_errors <= 5:
        st.warning("Minor issues. Monitor closely.")
    elif all_errors <= 10:
        st.warning("Moderate issues. Investigate soon.")
    else:
        st.error("CRITICAL. Immediate action required!")

    st.markdown("---")

    # --Per file breakdown--
    st.subheader("Per File Breakdown")
    for file_name in log_files:
        lines, errors, warnings, error_log, warning_log = analyze_log_file(file_name)

        with st.expander(f"{file_name}"):
            c1, c2, c3 = st.columns(3)
            c1.metric("Lines", lines)
            c2.metric("Errors", errors)
            c3.metric("Warnings", warnings)

    st.markdown("---")

    # --Charts--
    st.subheader("Visual Analysis")

    # ── Chart 1: Bar Chart — Errors vs Warnings per file ──
    st.write("#### Errors vs Warnings Per File")

    # Build data for bar chart
    chart_data = {
        "File": [],
        "Count": [],
        "Type": []
    }

    for file_name in log_files:
        lines, errors, warnings, err_log, warn_log = analyze_log_file(file_name)

        # Clean filename for display
        short_name = file_name.replace("logs/", "")

        chart_data["File"].append(short_name)
        chart_data["Count"].append(errors)
        chart_data["Type"].append("Errors")

        chart_data["File"].append(short_name)
        chart_data["Count"].append(warnings)
        chart_data["Type"].append("Warnings")

    # Create bar chart
    fig_bar = px.bar(
        chart_data,
        x="File",
        y="Count",
        color="Type",
        barmode="group",
        color_discrete_map={
            "Errors": "#FF4B4B",
            "Warnings": "#FFA500"
        },
        title="Errors vs Warnings Per Log File"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

    # ── Chart 2: Pie Chart — Log Level Distribution ──
    st.write("#### Log Level Distribution (All Files)")

    # Count INFO lines too
    total_errors = all_errors
    total_warnings = all_warnings
    total_info = all_lines - all_errors - all_warnings

    pie_data = {
        "Level": ["ERROR", "WARNING", "INFO"],
        "Count": [total_errors, total_warnings, total_info]
    }

    fig_pie = px.pie(
        pie_data,
        names="Level",
        values="Count",
        color="Level",
        color_discrete_map={
            "ERROR": "#FF4B4B",
            "WARNING": "#FFA500",
            "INFO": "#4B9EFF"
        },
        hole=0.5,
        title="Log Level Distribution Across All Files"
    )
    st.plotly_chart(fig_pie, use_container_width=True)

    # ── Chart 3: Error Timeline ────────────────────
    st.write("#### Error Timeline")

    # Build timeline data from error log
    timeline_data = {
        "Time": [],
        "Message": [],
        "File": []
    }

    for file_name in log_files:
        lines, errors, warnings, err_log, warn_log = analyze_log_file(file_name)
        short_name = file_name.replace("logs/", "")

        for entry in err_log:
            timeline_data["Time"].append(entry["time"])
            timeline_data["Message"].append(entry["message"])
            timeline_data["File"].append(short_name)

    fig_timeline = px.scatter(
        timeline_data,
        x="Time",
        y="File",
        hover_data=["Message"],
        color="File",
        title="Error Timeline Across Log Files",
        size_max=15
    )
    st.plotly_chart(fig_timeline, use_container_width=True)

    st.markdown("---")

    # --Error Details Table--
    st.subheader("Error Details")
    if all_error_logs:
        st.dataframe(all_error_logs, use_container_width=True)
    else:
        st.success("No errors found")

    st.markdown("---")

    # --Warning Details Table--
    st.subheader("Warning Details")
    if all_warning_logs:
        st.dataframe(all_warning_logs, use_container_width=True)
    else:
        st.success("No warnings found")
        # command : streamlit run dashboard.py