from itertools import chain
import pandas as pd
import src.xml_parser.generate_elmdir

def generate_elmdir(xml_text):

    tokens = src.xml_parser.generate_elmdir.string_to_tokens(xml_text) # , line_break='¶', quote_char='“'
    df = src.xml_parser.generate_elmdir.token_categorisation(tokens)    # tokens --> ['token', 'cat', 'push_pull']
    
    push_pulls = df['push_pull'].to_list()
    layers = src.xml_parser.generate_elmdir.obtain_layer_numbers(push_pulls)
    df['layer'] = pd.Series(layers) # --> ['layer']
    df = src.xml_parser.generate_elmdir.obtain_element_id(df)   # --> ['element_id']   
    
    # df_elmdir shows the location of start and end tags (i.e. boundaries) of each non-empty element
    df_elmdir = src.xml_parser.generate_elmdir.create_elmdir(df)
    df_elmdir, df_integrity = src.xml_parser.generate_elmdir.obtain_tags(df_elmdir, check_integrity=1)   # 'token' -->
    df_elmdir = df_elmdir.loc[:, ['main_id', 'tag', 'atr']]    # , 'atr' if desired

    df_elmdir_all_columns = [('main_id', 'fin'), ('main_id', 'ini'),
            ('token', 'fin'), ('token', 'ini'),
            ('push_pull', 'fin'), ('push_pull', 'ini'),
            ('ini_tag_atr', ''), ('ini_tag', ''), ('ini_atr', ''),
            ('fin_tag', ''),
            ('tag', ''), ('atr', '')]

    df_tags_inv = src.xml_parser.generate_elmdir.create_tags_inv(df_elmdir, include_atr=0)

    return tokens, df, df_elmdir, df_tags_inv, df_integrity

def extract_elements(tag_set, tokens, df_elmdir):

    """

    Return text associated with tags given in tag_set.
    
    Note: The list of extracted tokens are unique and sorted by index number
    i.e. the order they appear in the xml,
    though in most cases indexes differ from row numbers due to the dropping of empty rows.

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
    
    extract_modes = {'tag', 'content'}

    x = lambda v : v if v in extract_modes else ''
    tag_dict = {k : x(v) for (k, v) in tag_set}

    df = df_elmdir.copy()
    df['extract_mode'] = df['tag'].map(tag_dict)
    df = df[~df['extract_mode'].isna()]

    def get_ids(i, f, mode):

        # empty tags
        if f < 0:
            ids = (i,)

        # non-empty tags
        else:
            if mode == 'tag':
                ids = (i, f)
            elif mode == 'content':
                ids = tuple(range(i-1, f))
            else:
                ids = tuple(range(i, f+1))
        
        return ids

    extracted_ids = tuple((get_ids(i, f, mode) 
                            for (i, f, mode) 
                            in zip(df['main_id', 'ini'], df['main_id', 'fin'], df['extract_mode', ''])
                        ))
    extracted_ids = tuple(sorted(chain.from_iterable(extracted_ids)))
    extracted_ids = tuple(dict.fromkeys(extracted_ids))
    output = '\n'.join((tokens[i] for i in extracted_ids))

    return output

def main(xml_fp, out_fp, tag_set):

    with open(xml_fp, 'r', encoding='utf-8') as f:
        xml_text = f.read()

    tokens, df, df_elmdir, df_tags_inv, df_integrity = generate_elmdir(xml_text)
    extract_txt = extract_elements(tag_set, tokens, df_elmdir)

    with open(out_fp, 'w', encoding='utf-8') as f:
        f.write(extract_txt)