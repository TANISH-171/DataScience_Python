import numpy as np
import pandas as pd

l=[1,2,3,4,5,"6"]
print(type(l),l)

s=pd.Series(l)
print(type(s))
print(s)
print(s.dtype)
print(s.values)
print(s.index)
s.name="Numbers"
print(s)  
#indexing
print(s[0])
print(s[0:3])

#iloc
t=s.iloc[[0,1,3]]
print(t)    
index=["apple","banana","grapes","orange","kiwi","mango"]
s.index=index
print(s)
print(s["apple"])
print(s.iloc[0])    
#loc for label based indexing
print(s.loc[["apple","banana","grapes"]])

dict={"a":10,"b":20,"c":30}
print(type(dict))
s2=pd.Series(dict,name="Dict Series")
print(s2)

#conditional selection
print(s2>15)

#logical operators
print((s2>10) & (s2<30) )

#Not operator
print(~(s2>15))

#Modifying values
s2["a"]=100
print(s2)
print(s2.notnull().sum())
s3=pd.Series([1,np.nan,3,np.nan,5])
print(s3.notnull().sum())
print("Number of null values:",s3.isnull().sum())

data={
    "name":["Alice","Bob","Charlie","David","Eva","Frank"],
    "age":[24,27,22,32,29,36],
    "city":["New York",np.nan,"Chicago","Houston","Phoenix","Phoenix"]
}

df=pd.DataFrame(data)
print(type(df))
print(df.head(2))
print(df)
print(df.shape)
print(df.loc[1:3,["name","city"]])
print(df.columns)
print(df[["age"]])
df1=df.drop("city",axis=1,inplace=False)
print(df.describe())
print(df[["age"]].mean())

#broadcasting
df["age"]=df["age"]+5
print(df)

#renaming columns
df.rename(columns={"name":"full_name","age":"age_in_years"},inplace=True)
print(df["city"].unique())
print(df["city"].value_counts())