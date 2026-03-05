def start_end_mask(df, s_start, s_end, col=None, col_left=None, col_right=None):

    if not col_left:
        col_left = col
    if not col_right:
        col_right = col

    return df[col_left].str.startswith(s_start, na=False) & df[col_right].str.endswith(s_end, na=False)