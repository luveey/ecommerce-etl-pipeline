import pandas as pd
import logging
logger = logging.getLogger(__name__)
def transform(df_csv, df_api,df_db):

    logger.info(f'Liczba wierszy df_csv przed operacjami: {len(df_csv)}')
    logger.info(f'Liczba wierszy df_api przed operacjami: {len(df_api)}')
    logger.info(f'Liczba wierszy df_db przed operacjami: {len(df_db)}')

    df_api['currency'] = 'USD'

    df_csv = df_csv[df_csv['currency_to'] == 'PLN']

    temp = pd.merge(df_api,df_db, left_on='category', right_on='category_slug')

    logger.info(f'Liczba wierszy po merge na df_api oraz df_db: {len(temp)}')

    df_merged = pd.merge(temp, df_csv, left_on='currency', right_on='currency_from')

    logger.info(f'Liczba wierszy po merge na temp oraz df_csv: {len(df_merged)}')

    df_merged = df_merged[df_merged['currency'] == df_merged['currency_from']]

    logger.info(f'Liczba wierszy w df_merged po filtrze na currency: {len(df_merged)}')
    df_merged['price_pln'] = df_merged['price'] * df_merged['rate']
    df_merged['price_pln'] = df_merged['price_pln'].round(2)

    df_merged['quantity'] = 1
    df_merged['revenue_pln'] = df_merged['price_pln'] * df_merged['quantity']
    df_merged['margin_pln'] = df_merged['revenue_pln'] * (df_merged['margin_percent']/100)
    df_merged['created_at'] = pd.Timestamp.today().normalize()

    df = df_merged[['id','title','category_slug','category_name','price_pln','revenue_pln','margin_pln','created_at']].copy()

    #CLEANING

    df['title'] = df['title'].str.strip()

    df['category_slug'] = df['category_slug'].str.capitalize()
    df['category_slug'] = df['category_slug'].str.strip()

    df['category_name'] = df['category_name'].str.capitalize()
    df['category_name'] = df['category_name'].str.strip()

    df['price_pln'] = pd.to_numeric(df['price_pln'], errors='coerce').fillna(0).astype('Float64').round(2)
    df= df[df['price_pln'] > 0]

    logger.info(f'Liczba wierszy po filtze na df["price_pln"] : {len(df)}')

    df['revenue_pln'] = pd.to_numeric(df['revenue_pln'], errors='coerce').fillna(0).astype('Float64').round(2)
    df= df[df['revenue_pln'] > 0]

    logger.info(f'Liczba wierszy po filtze na df["revenue_pln"] : {len(df)}')

    df['margin_pln'] = pd.to_numeric(df['margin_pln'], errors='coerce').fillna(0).astype('Float64').round(2)
    df = df[df['margin_pln'] > 0]

    logger.info(f'Liczba wierszy po filtze na df["margin_pln"] : {len(df)}')

    logger.info(f'Finalna liczba wierszy  : {len(df)}')

    df_to_db = df

    logger.info(f'Liczba wierszy do zaladowania w bazie danych: {len(df_to_db)}')

    df_to_csv = df.groupby(by="category_slug").agg(
                category_slug = ('category_slug', 'max'),
                category_name = ('category_name', 'max'),
                total_revenue_pln = ('revenue_pln', 'sum'),
                total_margin_pln = ('margin_pln','sum'),
                avg_margin_pln = ('margin_pln', 'mean'),
                products_count = ('id', 'count'))

    df_to_csv = df_to_csv.sort_values(by='total_revenue_pln', ascending=False)

    logger.info(f'Liczba wierszy do zaladowania w pliku csv: {len(df_to_csv)}')

    logger.info("Zakonczono transformacje i czysczenie danych")
    return [df_to_db, df_to_csv]
