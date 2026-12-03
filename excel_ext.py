import pandas as pd

path = "/Users/debojitdey./Desktop/GENAI/LEC03/sample.pdf/Graphs-Complete-Course.pdf"
df = pd.read_excel(path)
print(df)

print(dir(pd))