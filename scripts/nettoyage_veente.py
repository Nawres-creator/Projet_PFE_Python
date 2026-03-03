import pandas as pd 
df_vente = pd.read_excel(
    r"C:\Users\nourh\Desktop\Projet_PFE_Python\Data\Vente.xlsx"
    )
df = df_vente.dropna(axis=1, how='all')
 
# les colonnes d’identification(liste)
id_cols = ['Code_Art', 'Article']

#colonne total_général
if 'Total général' in df.columns:
    df['Total_general'] = df['Total général']  
    df = df.drop(columns=['Total général'])    
else:
    df['Total_general'] = None

#liste des colonnes pas besoin de transformation 
value_cols = [ i for i in df.columns if i not in id_cols + ['Total_general']]

#transformation de colonne en ligne 
df_long = df.melt(id_vars=id_cols + ['Total_general'], value_vars=value_cols,
                  var_name='Année_Mois', value_name='Valeur')

#anée dans un colonne , mois dans un colonne(supprimer puis colonne année_mois) 
df_long['Année'] = df_long['Année_Mois'].str[:4].astype(int)
df_long['Mois'] = df_long['Année_Mois'].str[5:].astype(int) 
df_long = df_long.drop(columns=['Année_Mois'])

#supprimer les lignes total général
df_long = df_long[df_long['Code_Art'] != 'Total général']
df_long['Valeur'] = (
    df_long['Valeur']
    .replace(['', ' ', 'NaN', 'nan', 'NULL', 'null'], pd.NA)
    .fillna(0)
)
df_long = df_long[['Code_Art', 'Article', 'Année', 'Mois', 'Valeur', 'Total_general']]

df_long.to_excel(
    r"C:\Users\nourh\Desktop\Projet_PFE_Python\Data_clean\Vente_clean.xlsx", index=False
    )
print(df_long.head()) 







