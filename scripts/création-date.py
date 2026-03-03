import pandas as pd 
date_deb = "2020/01/01"
date_fin = pd.Timestamp.today().normalize()
df_date = pd.DataFrame(
    {"date":pd.date_range(start=date_deb,end=date_fin,freq="D")}
)

df_date["id_date"]=df_date["date"].dt.strftime("%Y%m%d").astype(int)
df_date["année"] = df_date["date"].dt.year
df_date["mois"] = df_date["date"].dt.month
df_date["trimestre"] = df_date["date"].dt.quarter




print(df_date.head())
df_date.to_excel(r"C:\Users\nourh\Desktop\Projet_PFE_Python\Data_clean\date.xlsx")