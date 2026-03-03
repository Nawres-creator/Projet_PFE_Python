import pandas as pd 
df_prod = pd.read_excel(
    r"C:\Users\nourh\Desktop\Projet_PFE_Python\Data\production.xlsx"
    )
df_prod = df_prod.rename(columns={'Article_Parent':'code_article'})
df_prod['LOT_0'] = (
    df_prod['LOT_0']
    .replace(['', ' ', 'NaN', 'nan', 'NULL', 'null'], pd.NA)
    .fillna(0)
)
df_prod = df_prod.drop(columns=['year','Statut','Situation'])
df_prod.to_excel(
    r"C:\Users\nourh\Desktop\Projet_PFE_Python\Data_clean\production_clean.xlsx",
    )
print(df_prod.head())









