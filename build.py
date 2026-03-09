import json
import subprocess
import codecs

# 1. Generate JSON parts
subprocess.run(["python3", "build_data1.py"], check=True)
subprocess.run(["python3", "build_data2.py"], check=True)
subprocess.run(["python3", "build_data3.py"], check=True)

# 2. Read JSON parts
with open("data_part1.json", "r", encoding="utf-8") as f:
    d1 = json.load(f)
with open("data_part2.json", "r", encoding="utf-8") as f:
    d2 = json.load(f)
with open("data_part3.json", "r", encoding="utf-8") as f:
    d3Data = json.load(f)
    d3 = d3Data["p3"]
    premium = d3Data["premium"]

all_destinations = d1 + d2 + d3

# 3. Read template and JS/CSS
with open("template.html", "r", encoding="utf-8") as f:
    html = f.read()
with open("planner.css", "r", encoding="utf-8") as f:
    css = f.read()
with open("planner.js", "r", encoding="utf-8") as f:
    js = f.read()

# 4. Inject
# Serialize data to Javascript variables
dest_js = "const destinations = " + json.dumps(all_destinations, ensure_ascii=False) + ";\n"
premium_js = "const premiumDestinations = " + json.dumps(premium, ensure_ascii=False) + ";\n"
data_js = dest_js + premium_js

html = html.replace("/* CSS_PLACEHOLDER */", css)
html = html.replace("// DATA_PLACEHOLDER", data_js)
html = html.replace("// JS_PLACEHOLDER", js)

# 5. Output Final HTML
# I'll output it directly into the current directory
with open("Essen_Family_Travel_Planner.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Build successful! Output: Essen_Family_Travel_Planner.html")
