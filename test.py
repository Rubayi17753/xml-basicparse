import src.xml_parser

def main():

    xml_fp = 'test/sample.xml'

    with open(xml_fp, 'r', encoding='utf-8') as f:
        xml_text = f.read()

    tokens = src.xml_parser.string_to_tokens(xml_text)
    print(tokens)

    category_fp = src.xml_parser.token_parser_pd(tokens)

if __name__ == '__main__':
    main()