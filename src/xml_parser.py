import pandas as pd
import src.utils

def string_to_tokens(s):

    sep = '\x1f'
    s = s.replace('<', f'{sep}<')
    s = s.replace('>', f'>{sep}')
    tokens = s.split(sep)

    # CDATA and comments to be handled here (forthcoming)
    # <![CDATA[ ... ]]>
    # <!-- -->

    return tokens

def token_parser_pd(tokens):

    df = pd.DataFrame(tokens, columns=['tokens'])
    df['category'] = None

    mask_dict = {
        'start' : ('<', '>'),
        'end' : ('</', '>'),
        'emel' : ('<', '/>'),
        'declaration' : ('<?', '>'),
        'instruction' : ('<!', '>'),
        'comment' : ('<!--', '>'),
    }

    # recognition of malforms (tokens containing only <, only >, > before <, etc.) forthcoming

    for cat, start_end in mask_dict.items():
        mask = src.utils.start_end_mask(df, *start_end, col='tokens')
        df.loc[mask, 'category'] = cat

    print(df)
    exit()