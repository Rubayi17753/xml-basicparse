# <?xml version=“1.0“ encoding=“UTF-8“?>
# <library xmlns:xlink=“http://www.w3.org/1999/xlink“¶         xmlns:meta=“http://example.org/meta“¶         id=“lib-001“>
## <?processing instruction example?>
## <meta:info created=“2026-03-02“ version=“1.0“>
### <meta:owner>
#### Example Organization
### </meta:owner>
### <meta:description>
"#### A small XML file to test tokenization,¶      nesting, attributes, namespaces, and CDATA.¶"
### </meta:description>
## </meta:info>
## <section name=“Fiction“>
### <book id=“b1“ available=“true“>
#### <title>
##### The Example Novel
#### </title>
#### <author>
##### Jane Doe
#### </author>
#### <link xlink:href=“https://example.org/book/b1“ />
### </book>
### <book id=“b2“ available=“false“>
#### <title>
##### Another Story
#### </title>
#### <author>
##### John Smith
#### </author>
#### <notes>
##### Line 1¶        Line 2¶        Line 3¶
#### </notes>
### </book>
## </section>
## <section name=“Non-Fiction“>
### <book id=“b3“>
#### <title>
##### XML &amp; You
#### </title>
#### <author>
##### Alex Roe
#### </author>
#### <price currency=“USD“>
##### 29.99
#### </price>
#### <empty-element-example />
### </book>
## </section>
# </library>
