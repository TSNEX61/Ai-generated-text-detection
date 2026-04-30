import markdown

md_file = r"C:\Users\TM GLOBAL RESOURCES\.gemini\antigravity\brain\1f15377f-a86f-4696-ad18-16a62db3caba\IEEE_Report_AI_Text_Detection.md"
html_file = r"d:\AI_DETECTOR\DM_LAB_PROJECT - Copy\IEEE_Report_AI_Text_Detection.html"

with open(md_file, "r", encoding="utf-8") as f:
    text = f.read()

html = markdown.markdown(text, extensions=['fenced_code', 'tables'])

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
