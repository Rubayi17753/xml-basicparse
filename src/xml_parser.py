import pandas as pd
import src.generate_elmdir

def generate_elmdir(xml_text):

    tokens = src.generate_elmdir.string_to_tokens(xml_text) # , line_break='¶', quote_char='“'
    df = src.generate_elmdir.token_categorisation(tokens)    # tokens --> ['token', 'cat', 'push_pull']
    
    push_pulls = df['push_pull'].to_list()
    layers = src.generate_elmdir.obtain_layer_numbers(push_pulls)
    df['layer'] = pd.Series(layers) # --> ['layer']
    df = src.generate_elmdir.obtain_element_id(df)   # --> ['element_id']   
    
    # df_elmdir shows the location of start and end tags (i.e. boundaries) of each non-empty element
    df_elmdir = src.generate_elmdir.create_elmdir(df)
    df_elmdir, df_integrity = src.generate_elmdir.obtain_tags(df_elmdir, check_integrity=1)   # 'token' -->
    df_elmdir = df_elmdir.loc[:, ['main_id', 'tag', 'atr']]    # , 'atr' if desired

    df_elmdir_all_columns = [('main_id', 'fin'), ('main_id', 'ini'),
            ('token', 'fin'), ('token', 'ini'),
            ('push_pull', 'fin'), ('push_pull', 'ini'),
            ('ini_tag_atr', ''), ('ini_tag', ''), ('ini_atr', ''),
            ('fin_tag', ''),
            ('tag', ''), ('atr', '')]

    df_tags_inv = src.generate_elmdir.create_tags_inv(df_elmdir, include_atr=0)

    return tokens, df, df_elmdir, df_tags_inv, df_integrity

def extract_elements(tags, tokens, df_elmdir):

    """
    tag_set (iterable)
    ((tag1, extract_mode1), (tag2, extract_mode2), ...)

    tag (string)
    Retain initial ! and ? in declarations, PIs, etc. where present.
        --> '?tag' '!tag'
    Empty tags: / after tag, no spacing.
        --> 'tag/'
        This sets empty tags apart from non-empty tags which may share the same name.
        See generate_elmdir.obtain_tags

    extract_mode (string)
    Specify which tokens will be included in the text generated.
        'tag' : only extract tags (both opening and closing). Attributes included.
        'tag_no_atr' : only extract tags (both opening and closing). Attributes omitted.
        'content' : only extract content
        Any other value (preferably '') : extract element (tags and content)
    extract_mode is irrelevant to empty tags, but is required for symmetry ('' preferable).
    Return the same value, i.e. the token itself, regardless of the value of param1.    
    
    """
    
    df = df_elmdir.copy()[df.isin(tags)]
    df = df
    
