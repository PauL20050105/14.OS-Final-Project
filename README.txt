GROUP 14 — TOPIC 3 WEBSITE AND SOURCE-CODE PACKAGE

PACKAGE CONTENTS
- index.html: Report website; all seven charts are embedded in this HTML file.
- website_source_code.txt: Raw HTML source code for index.html.
- requirements.txt: Python package dependencies.
- python_code/chart1.py ... chart7.py: Seven chart-generation programs.

DATASET
The source CSV is intentionally not included in this ZIP.
Obtain the original file CAM-01-SRV-lvm0.csv separately from the dataset
source documented in the report. Keep the CSV headerless and unchanged.

ENVIRONMENT
Recommended: Python 3.10 or newer.
Install the required packages from the package folder:
    python -m pip install -r requirements.txt

REGENERATING THE CHARTS
Run commands from the package's root folder. Replace the CSV path if your
dataset is stored elsewhere.

    python python_code/chart1.py CAM-01-SRV-lvm0.csv chart1.png
    python python_code/chart2.py CAM-01-SRV-lvm0.csv chart2.png
    python python_code/chart3.py CAM-01-SRV-lvm0.csv chart3.png
    python python_code/chart4.py CAM-01-SRV-lvm0.csv chart4.png
    python python_code/chart5.py CAM-01-SRV-lvm0.csv chart5.png
    python python_code/chart6.py CAM-01-SRV-lvm0.csv chart6.png
    python python_code/chart7.py CAM-01-SRV-lvm0.csv chart7.png

Each script accepts two command-line arguments:
    <input_csv_path> <output_image_path>

DATA FORMAT AND ANALYSIS NOTES
The scripts expect a headerless CSV with seven columns in this order:
Timestamp, Hostname, DiskNumber, Type, Offset, Size, ResponseTime.
Timestamp and ResponseTime are interpreted using the documented 100-ns
FILETIME convention; sizes and offsets are in bytes.
Chart 6 classifies consecutive logical-offset transitions using five
categories and a 4 KiB small-forward-gap threshold.
Chart 7 groups hourly request counts into low, medium, and high activity
bands, then compares median and P95 response times for reads and writes.

REPRODUCIBILITY
Use the same source trace, field order, unit conversions, and thresholds
described in the report. The scripts regenerate individual chart images;
the supplied index.html keeps the report's current chart images embedded
for convenient offline viewing. To refresh the embedded images after
regeneration, the image data in index.html must also be updated.
