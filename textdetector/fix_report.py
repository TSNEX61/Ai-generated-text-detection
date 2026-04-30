import os
import shutil
import markdown

# Paths
artifact_dir = r"C:\Users\TM GLOBAL RESOURCES\.gemini\antigravity\brain\1f15377f-a86f-4696-ad18-16a62db3caba"
script_dir = r"d:\AI_DETECTOR\DM_LAB_PROJECT - Copy\textdetector"
images_dir = os.path.join(script_dir, "report_images")
md_file = os.path.join(artifact_dir, "IEEE_Report_AI_Text_Detection.md")
html_file = os.path.join(script_dir, "IEEE_Report_AI_Text_Detection.html")

# 1. Create images directory
os.makedirs(images_dir, exist_ok=True)

# 2. Copy images
for file in os.listdir(artifact_dir):
    if file.endswith(".png"):
        src = os.path.join(artifact_dir, file)
        dst = os.path.join(images_dir, file)
        shutil.copy2(src, dst)

# 3. Read markdown
with open(md_file, "r", encoding="utf-8") as f:
    text = f.read()

# 4. Replace artifact path with relative path 'report_images/'
path_to_replace1 = artifact_dir.replace("\\", "/") + "/"
path_to_replace2 = artifact_dir + "\\\\"
path_to_replace3 = artifact_dir + "/"

text = text.replace(path_to_replace1, "report_images/")
text = text.replace(path_to_replace2, "report_images/")
text = text.replace(path_to_replace3, "report_images/")
text = text.replace("C:/Users/TM%20GLOBAL%20RESOURCES/.gemini/antigravity/brain/1f15377f-a86f-4696-ad18-16a62db3caba/", "report_images/")

# 5. Convert to HTML
html = markdown.markdown(text, extensions=['fenced_code', 'tables'])

# 6. Save HTML
html_full = f"""
<html>
<head>
<style>
body {{font-family: 'Times New Roman', serif; margin: 40px auto; max-width: 800px; line-height: 1.6;}}
img {{max-width: 100%; height: auto; display: block; margin: 20px auto;}}
table {{border-collapse: collapse; width: 100%;}}
th, td {{border: 1px solid #ddd; padding: 8px;}}
</style>
</head>
<body>
{html}
</body>
</html>
"""

with open(html_file, "w", encoding="utf-8") as f:
    f.write(html_full)

print("HTML File successfully regenerated with proper relative image paths.")
