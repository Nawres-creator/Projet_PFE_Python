import pandas as pd 
df_prod = pd.read_excel(r"C:\Users\nourh\Desktop\Projet_PFE_Python\Data\production.xlsx")
df_article = df_prod[['Article_Parent', 'DES_Article','TSICOD_0']]
df_article = df_article.drop_duplicates(subset= 'Article_Parent')
print(df_article.head())
df_article = df_article.rename(columns={'Article_Parent':'code_article'})
df_article["marché"]="autre"
df_article.loc[df_article["TSICOD_0"].str.upper().str.contains("EX", na=False),'marché'] = "Export"
df_article.loc[df_article["TSICOD_0"].str.upper().str.contains("SF|LW|PM|PR|MD", na=False),'marché'] = "Local"

df_article.to_excel(r"C:\Users\nourh\Desktop\Projet_PFE_Python\Data_clean\article_clean.xlsx", index=False)
print(df_article.head())







