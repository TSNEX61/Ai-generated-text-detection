import os
import markdown

artifact_dir = r"C:\Users\TM GLOBAL RESOURCES\.gemini\antigravity\brain\1f15377f-a86f-4696-ad18-16a62db3caba"
script_dir = r"d:\AI_DETECTOR\DM_LAB_PROJECT - Copy\textdetector"
md_file = os.path.join(artifact_dir, "IEEE_Report_AI_Text_Detection.md")
html_file = os.path.join(script_dir, "IEEE_Report_AI_Text_Detection.html")

with open(md_file, "r", encoding="utf-8") as f:
    text = f.read()

# Find all images in the artifact directory
for file in os.listdir(artifact_dir):
    if file.endswith(".png"):
        # Native absolute paths for Microsoft Word/Windows!
        abs_path = os.path.join(script_dir, "report_images", file)
        
        # Replace normal path strings with absolute URIs
        path1 = artifact_dir.replace("\\", "/") + "/" + file
        path2 = artifact_dir + "\\\\" + file
        path3 = artifact_dir + "\\" + file
        path4 = artifact_dir + "/" + file
        
        text = text.replace(path1, abs_path)
        text = text.replace(path2, abs_path)
        text = text.replace(path3, abs_path)
        text = text.replace(path4, abs_path)
        text = text.replace(f"C:\\Users\\TM GLOBAL RESOURCES\\.gemini\\antigravity\\brain\\1f15377f-a86f-4696-ad18-16a62db3caba\\{file}", abs_path)
        text = text.replace(f"C:/Users/TM%20GLOBAL%20RESOURCES/.gemini/antigravity/brain/1f15377f-a86f-4696-ad18-16a62db3caba/{file}", abs_path)

html = markdown.markdown(text, extensions=['fenced_code', 'tables'])

html_full = f"""
<html>
<head>
<style>
body {{font-family: 'Times New Roman', serif; margin: 40px auto; max-width: 800px; line-height: 1.6; background-color: white; color: black;}}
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

print("Native absolute path HTML generated!")
