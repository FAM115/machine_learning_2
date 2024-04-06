def feat_age(df):
    df1 = df.copy()
    df1 = df1.assign(Age=lambda x: x.Year_Sold - x.Year_Built).drop('Year_Built', axis=1)
    return df1