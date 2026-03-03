import pandas as pd 
df_stock = pd.read_excel(r"C:\Users\nourh\Desktop\Projet_PFE_Python\Data\stock.xlsx") 

df_stock["Catégorie"]= "autre"
df_stock.loc[df_stock["Des_Article"].str.upper().str.contains("BOITE"),'Catégorie'] = "EMPB"
df_stock.loc[df_stock["Des_Article"].str.upper().str.contains("CARTON"),'Catégorie'] = "EMPC"
df_stock.loc[df_stock["Des_Article"].str.upper().str.contains("COUVERCLE"),'Catégorie'] = "EMPCO"
df_stock.loc[df_stock["Des_Article"].str.upper().str.contains("SEL ALIMENTAIRE"),'Catégorie'] = "MP"
df_stock.loc[df_stock["Des_Article"].str.upper().str.contains("HUILE"),'Catégorie'] = "HUILE "
df_stock.loc[df_stock["Des_Article"].str.upper().str.startswith("THON"),'Catégorie'] = "PDTF"
df_stock.loc[df_stock["Des_Article"].str.upper().str.startswith(("CONGELE", "LONGE S_F")), 'Catégorie']="MPTHON"


df_stock["Nature"]= "autre"
df_stock.loc[df_stock["Des_Article"].str.upper().str.contains("BOITE"),'Nature'] = "Boite"
df_stock.loc[df_stock["Des_Article"].str.upper().str.contains("CARTON"),'Nature'] = "Carton"
df_stock.loc[df_stock["Des_Article"].str.upper().str.contains("COUVERCLE"),'Nature'] = "Couvercle"
df_stock.loc[df_stock["Des_Article"].str.upper().str.contains("SEL ALIMENTAIRE"),'Nature'] = "Sel alimentaire"
df_stock.loc[df_stock["Des_Article"].str.upper().str.contains("HUILE"),'Nature'] = "Huile "
df_stock.loc[df_stock["Des_Article"].str.upper().str.startswith("THON"),'Nature'] = "Produits finis "
df_stock.loc[df_stock["Des_Article"].str.upper().str.startswith(("CONGELE", "LONGE S_F")), 'Nature']= "Thon"

df_stock.to_excel(r"C:\Users\nourh\Desktop\Projet_PFE_Python\Data\stock_structuré.xlsx",index = False)

