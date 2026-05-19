import pandas as pd
import numpy as np
np.random.seed(53)
n=5000
cities=["Chicago","New York","Los Angeles","Houston","Phoenix"]
categories=["Electronics","Clothing","Home","Beauty","Sports"]
df=pd.DataFrame({
    "order_id":[f"ID{i+1:05d}" for i in range(n)],
    "city":np.random.choice(cities,n),
    "product_category":np.random.choice(categories,n),
    "price":np.random.randint(20,500,n),
    "discount_percent":np.random.randint(0,50,n),
    "delivery_days": np.random.randint(1,10,n),
    "customer_rating":np.random.randint(1,6,n),
    "repeat_customers":np.random.choice(["Yes","No"],n,p=[0.4,0.6])
})
df["returned"]=np.where(
    (df["delivery_days"]>6) | (df["customer_rating"]<=2)| (df["discount_percent"]>35),
    "Yes",
    "No"
)
df["final_price"]=df["price"]-(df["price"]*df["discount_percent"]/100)
print(df.head())
print(df.groupby("city")["returned"].value_counts(normalize=True))
print(df.groupby("product_category")["discount_percent"].mean())
print(df.groupby("returned")[["price","discount_percent","delivery_days","customer_rating","final_price"]].mean())
print(df[["price","discount_percent","delivery_days","customer_rating"]].corr())

