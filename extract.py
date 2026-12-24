import pandas as pd

print("Extract Data")

data = {
    'id':[100,101,102,103],
    'name':['raj','jar','mar','sam'],
    'Age':[33,22,34,21]
}

df = pd.DataFrame(data)

print(df)