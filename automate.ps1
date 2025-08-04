# Navigate to project
Set-Location "$HOME\traffic-move"

# Create and activate virtual environment
python -m venv env
.\env\Scripts\Activate.ps1

# Install required packages
pip install pandas matplotlib

# Save dependencies
pip freeze > requirements.txt

# Run simulation
python traffic_sim.py

# Create simple report
$report = @"
Traffic Congestion Analysis Report
===================================
Generated on: $(Get-Date)

7-day traffic data simulating morning, afternoon, and evening flow.

Data File: traffic_data.csv  
Chart Image: traffic_summary.png
"@
$report | Out-File -FilePath "Traffic_Report.txt"

# Git setup and push
git init
git remote add origin https://github.com/ukpenweb/traffic-move.git
git add .
git commit -m "Initial traffic congestion simulation project"
git branch -M main
git push -u origin main
