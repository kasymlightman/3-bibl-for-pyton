import pandas as pd

data = {"Имя": ["Алиса", "Боб"], "Баллы": list((80, 95))}
df = pd.DataFrame(data)
print(df[df["Баллы"] > 85])

