from src.xml_parser import generate_elmdir

def main():

    xml_fp = 'test/sample.xml'
    out_fp = 'test/sample.md'

    with open(xml_fp, 'r', encoding='utf-8') as f:
        xml_text = f.read()

    df, df_elmdir, df_tags_inv = generate_elmdir(xml_text)