import pandas as pd
import src.xml_parser.generate_elmdir
import src.xml_parser.xml_parser

def main():

    xml_fp = 'test/sample.xml'
    out_fp = 'test/sample.md'

    with open(xml_fp, 'r', encoding='utf-8') as f:
        xml_text = f.read()

    tokens = src.xml_parser.generate_elmdir.string_to_tokens(xml_text, line_break='¶', quote_char='“')
    df = src.xml_parser.generate_elmdir.token_categorisation(tokens)    # tokens --> ['token', 'cat', 'push_pull']
    
    push_pulls = df['push_pull'].to_list()
    layers = src.xml_parser.generate_elmdir.obtain_layer_numbers(push_pulls)
    df['layer'] = pd.Series(layers) # --> ['layer']

    df = src.xml_parser.generate_elmdir.obtain_element_id(df)   # --> ['element_id']   
    
    # df_elmdir shows the location of start and end tags (i.e. boundaries) of each non-empty element
    df_elmdir = src.xml_parser.generate_elmdir.create_elmdir(df)
    df_elmdir, df_integrity = src.xml_parser.generate_elmdir.obtain_tags(df_elmdir)   # 'token' -->        
    df_elmdir = df_elmdir.loc[:, ['main_id', 'tag', 'atr']]    # , 'atr' if desired

    df_elmdir_all_columns = [('main_id', 'fin'), ('main_id', 'ini'),
            ('token', 'fin'), ('token', 'ini'),
            ('push_pull', 'fin'), ('push_pull', 'ini'),
            ('ini_tag_atr', ''), ('ini_tag', ''), ('ini_atr', ''),
            ('fin_tag', ''),
            ('tag', ''), ('atr', '')]

    df_tags_inv = src.xml_parser.generate_elmdir.create_tags_inv(df_elmdir, include_atr=0)

    # print(df)
    # print(df_elmdir)
    # print(df_tags_inv)

    tag_set = (('section', 'tag'), ('title', ''), ('author', 'content'), 
                ('empty-element-example/', ''), ('?xml', '')
                )
    xml_text_extract = src.xml_parser.xml_parser.extract_elements(tag_set, tokens, df_elmdir)
    print(xml_text_extract)
    # df = src.xml_parser.xml_to_md.generate_md(df)
    # df['text'].to_csv(out_fp, header=None, index=False)