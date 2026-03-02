import pandas as pd
import src.utils

def string_to_tokens(s):

    sep = '\x1f'
    s = s.replace('<', f'{sep}<')
    s = s.replace('>', f'>{sep}')
    tokens = s.split(sep)

    return tokens

def token_parser_pd(tokens):

    def here_mask(s_start, s_end):
        return (
            src.utils.start_end_mask(df, s_start, s_end, col='tokens')
            & df['category'].isna()
        )

    df = pd.DataFrame(tokens, columns=['tokens'])
    df['category'] = None

    mask_dict = {
        'comment' : ('<!--', '>'),
        'instruction' : ('<!', '>'),
        'declaration' : ('<?', '>'),
        'emel' : ('<', '/>'),
        'end' : ('</', '>'),
        'start' : ('<', '>'),
    }

    # recognition of malforms (tokens containing only <, only >, > before <, etc.) forthcoming

    for cat, start_end in mask_dict.items():
        mask = here_mask(*start_end)
        df.loc[mask, 'category'] = cat

    print(df)
    exit()