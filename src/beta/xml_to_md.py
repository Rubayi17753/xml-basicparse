def generate_md(df):

    def asterisk(n):
        return '#' * (n + 1)

    df['text'] = df['layer'].apply(asterisk) + ' ' + df['token']
    return df

