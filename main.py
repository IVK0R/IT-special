import pandas as pd
#pd.set_option('display.max_columns', None)
data = pd.read_csv('wine.csv')
new_data = data.drop('region_2', axis=1)
new_data = new_data.dropna(subset=['country'])
mean_price = new_data['price'].sum()/new_data['price'].count()
new_data['price'] = new_data['price'].fillna(mean_price)
print(new_data.groupby(['country', 'price']).count())