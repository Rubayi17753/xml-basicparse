import pandas as pd
import src.xml_parser.utils

def string_to_tokens(s, line_break=None, quote_char=None):

    if line_break:
        s = s.replace('\n', line_break)
    if quote_char:
        s = s.replace('"', '“')

    sep = '\x1f'
    s = s.replace('<', f'{sep}<')
    s = s.replace('>', f'>{sep}')
    tokens = s.split(sep)

    # Cleanup
    tokens = [t.strip(line_break).strip().strip('\t') for t in tokens]
    tokens = [t for t in tokens if t]

    # CDATA and comments to be handled here (forthcoming)
    # <![CDATA[ ... ]]>
    # <!-- -->

    return tokens

def token_categorisation(tokens):

    mask_dict = {
        # Each mask overrides earlier ones
        'ini' : ('<', '>'),
        'fin' : ('</', '>'),
        'empty' : ('<', '/>'),   # empty-element
        'declaration' : ('<?', '>'),
        'instruction' : ('<!', '>'),
        'comment' : ('<!--', '>'),
    }

    # Recognition of malforms (tokens containing only <, only >, > before <, etc.) forthcoming

    df = pd.DataFrame(tokens, columns=['token'])

    df['cat'] = None
    for cat, start_end in mask_dict.items():
        mask = src.xml_parser.utils.start_end_mask(df, *start_end, col='token')
        df.loc[mask, 'cat'] = cat

    df['push_pull'] = 0
    mask = df['cat'] == 'ini'
    df.loc[mask, 'push_pull'] += 1
    df['push_pull'] = df['push_pull'].shift(1)

    df['push_pull'] = df['push_pull'].fillna(0).astype(int)
    mask = df['cat'] == 'fin'
    df.loc[mask, 'push_pull'] += -1

    return df

def obtain_layer_numbers(push_pulls):
    
    curr_layer, layers = 0, list()

    for p in push_pulls:
        curr_layer += p
        layers.append(curr_layer)

    return layers

def obtain_element_id(df):

    df.index.name = 'main_id'
    df = df.sort_values(by=['layer', 'main_id'])

    df['cat_num'] = 1
    df.loc[df['cat'] == 'fin', 'cat_num'] = 0
    df['element_id'] = df.groupby('layer')['cat_num'].cumsum()
    
    df = df.drop(columns=['cat_num'])
    df = df.sort_values(by='main_id')

    return df

def create_elmdir(df):

    df['cat_ps'] = df['cat'].copy()
    df.loc[df['cat'] != 'fin', 'cat_ps'] = 'ini'
    df = df.reset_index().set_index(['cat_ps', 'layer', 'element_id'])
    df = df.unstack(level=0, fill_value=None)    # level 0 for 'cat'

    df['main_id'] = df['main_id'].fillna(-1).astype(int)
    df['push_pull'] = df['push_pull'].fillna(-1).astype(int)

    return df

def obtain_tags(df, check_integrity=0, include_atr=0):

    mask1 = ~df[('cat', 'ini')].isna()
    mask2 = df[('cat', 'ini')] == 'ini'
    mask3 = df[('cat', 'ini')] == 'empty'
    
    df.loc[mask1, 'ini_tag_atr'] = df.loc[mask1, ('token', 'ini')].str[1:-2].str.strip()
    df.loc[mask2, 'ini_tag_atr'] = df.loc[mask2, ('token', 'ini')].str[1:-1].str.strip()
    
    df['ini_tag_atr'] = df['ini_tag_atr'].str.split()
    df['ini_tag'] = df['ini_tag_atr'].str[0]
    df['ini_atr'] = df['ini_tag_atr'].str[1:]
    df['fin_tag'] = df[('token', 'fin')].str[2:-1].str.strip()
    
    df['tag'] = df['ini_tag']
    df.loc[mask3, 'tag'] += '/'
    df['atr'] = df['ini_atr']

    if check_integrity:
        # Checks integrity of element directory df
        # i.e. checks if each paired initial and final tags are the same

        mask1 = df['ini_tag'] != df['fin_tag']
        mask2 = ~df['fin_tag'].isna()

        df2 = df.copy()
        df2['mismatch'] = 0
        df2.loc[mask1 & mask2, 'mismatch'] = 1
        df2 = df2.loc[df2['mismatch'] == 1]

    return df, df2 if check_integrity else df

def create_tags_inv(df_elmdir, include_atr=0):

    index_cols = ['tag', 'atr'] if include_atr else ['tag']

    df = df_elmdir.copy().reset_index()
    df = df.loc[:, ['layer', *index_cols]]    # , 'element_id' if desired
    df = df.drop_duplicates()
    df.columns = df.columns.get_level_values(0)
    df2 = df.pivot_table(values='layer', index=index_cols, aggfunc=list)

    return df2