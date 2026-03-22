def build_features(df):
    df['return'] = df['Close'].pct_change()
    return df.dropna()
