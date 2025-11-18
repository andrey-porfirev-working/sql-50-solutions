import pandas as pd

def find_products(products: pd.DataFrame) -> pd.DataFrame:
    subset = products[['product_id', 'low_fats', 'recyclable']]
    mask = (subset['low_fats'] == 'Y') & (subset['recyclable'] == 'Y')
    return subset.loc[mask, ['product_id']]