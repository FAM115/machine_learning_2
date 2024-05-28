def feat_age(df):
    df1 = df.copy()
    df1 = df1.assign(Age=lambda x: x.YrSold - x.YearBuilt).drop("YearBuilt", axis=1)
    return df1
