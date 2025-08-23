import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as sts

vgsales_import = pd.read_csv('/Users/arthurcervantes/Documents/Pessoais/Datacamp/projetos/vgsales.csv')
vgsales = pd.DataFrame(vgsales_import)

column_names = {'Rank':'rank', 
                'Name':'name', 
                'Platform':'platform', 
                'Year':'year', 
                'Genre':'genre', 
                'Publisher':'publisher', 
                'NA_Sales':'na_sales',
                'EU_Sales':'eu_sales', 
                'JP_Sales':'jp_sales', 
                'Other_Sales':'other_sales', 
                'Global_Sales':'global_sales'}

vgsales = vgsales.rename(columns=column_names)

vgsales['name'] = vgsales['name'].str.lower()
vgsales['platform'] = vgsales['platform'].str.lower()
vgsales['genre'] = vgsales['genre'].str.lower()
vgsales['publisher'] = vgsales['publisher'].str.lower()
vgsales['decade'] = (vgsales['year'] // 10) * 10

vg_genre = vgsales.groupby('genre').agg({'na_sales':'sum', 'eu_sales':'sum', 'jp_sales':'sum', 'other_sales':'sum'}).sort_values('na_sales', ascending=False)
print(vg_genre.head())

cores = sns.color_palette("magma", n_colors=len(vg_genre.columns))
vg_genre.plot(kind='bar', width=0.8, rot=0, color=cores, xlabel='')
plt.title('Global sales per genre (in millions)')
plt.legend(['North America', 'Europe', 'Japan', 'Other'])

vgs_sorted = vgsales.sort_values('year')
vgs_sorted.plot(x='decade', y='global_sales')
plt.show()

print(vgsales)
