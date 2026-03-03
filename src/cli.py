import sys
from src.xml_parser import generate_elmdir
from src.xml_parser import extract_elements

processes2 = [extract_elements]
processes2_str = ['extract_elements', ]
len_processes2 = len(processes2_str)

def run_generate_elmdir(xml_fp):
    with open(xml_fp, 'r', encoding='utf-8') as f:
        xml_text = f.read()
    tokens, df, df_elmdir, df_tags_inv, df_integrity = generate_elmdir(xml_text)

def main():

    path = sys.argv[1]


    text = '''.xml parsed and dfs written. What next?
        Available processes:
        '''
    print(text)
    
    text = '\n'.join([f'{i + 1}. {p}' for i, p in processes2_str.enumerate()])
    print(text)
    
    s, n = '', -1
    while not s.isdigit and n < 0 and n > len_processes2:
        s = input()
        if s.isdigit:
            n = int(s) + 1

    



