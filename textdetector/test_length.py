import pandas as pd

try:
    df = pd.read_csv("data/cleaned_dataset.csv")
    print("Label 0 avg word count:", df[df['label']==0]['word_count'].mean())
    print("Label 1 avg word count:", df[df['label']==1]['word_count'].mean())
    print("Label 0 min/max word count:", df[df['label']==0]['word_count'].min(), df[df['label']==0]['word_count'].max())
    print("Label 1 min/max word count:", df[df['label']==1]['word_count'].min(), df[df['label']==1]['word_count'].max())
except Exception as e:
    print(e)
