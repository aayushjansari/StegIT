with open('/workspace/StegIT/TextInImage.html', 'r') as f:
    content = f.read()

content = content.replace('<script src="https://ajax.googleapis.com/ajax/libs/jquery/1.11.1/jquery.min.js"></script>\n        <script type="text/JavaScript" src="Texthidescript.js"></script>', '<script type="text/JavaScript" src="Texthidescript.js"></script>')

with open('/workspace/StegIT/TextInImage.html', 'w') as f:
    f.write(content)
