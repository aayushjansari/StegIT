import re

with open('/workspace/StegIT/TextInImage.html', 'r') as f:
    content = f.read()

# Fix ml-auto to ms-auto
content = content.replace('ml-auto', 'ms-auto')

# Remove double <body>
content = content.replace('<body>\n<body', '<body')

# Remove double </footer>
content = content.replace('</footer>\n        </footer>', '</footer>')

# Move <style> inside <head>
style_match = re.search(r'<style>.*?</style>', content, re.DOTALL)
if style_match:
    style_str = style_match.group(0)
    content = content.replace(style_str, '')
    content = content.replace('</head>', style_str + '\n</head>')

# Fix multiple id="myCanvas"
content = content.replace('<canvas id="myCanvas" height="300px" width="300px"></canvas>', '<canvas class="myCanvas" height="300px" width="300px"></canvas>')
content = content.replace('<canvas id="myCanvas"></canvas>', '<canvas class="myCanvas"></canvas>')
content = content.replace('#myCanvas', '.myCanvas')

# Remove old bootstrap 3
content = content.replace('<link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/3.3.1/css/bootstrap.min.css">\n', '')
content = content.replace('<script src="https://maxcdn.bootstrapcdn.com/bootstrap/3.3.1/js/bootstrap.min.js"></script>\n', '')

# Fix bootstrap 5 tabs
content = content.replace('data-toggle="tab"', 'data-bs-toggle="tab"')
content = content.replace('<li role="presentation" class="active"> <a href="#encode" data-bs-toggle="tab"', '<li role="presentation" class="nav-item"> <a class="nav-link active" href="#encode" data-bs-toggle="tab"')
content = content.replace('<li role="presentation"> <a href="#decode" data-bs-toggle="tab"', '<li role="presentation" class="nav-item"> <a class="nav-link" href="#decode" data-bs-toggle="tab"')
content = content.replace('class="tab-pane active"', 'class="tab-pane fade show active"')
content = content.replace('class="tab-pane"', 'class="tab-pane fade"')

# Fix scripts order
content = content.replace('<script src="assets/bootstrap/js/bootstrap.min.js"></script>', '<script src="https://ajax.googleapis.com/ajax/libs/jquery/1.11.1/jquery.min.js"></script>\n    <script src="assets/bootstrap/js/bootstrap.min.js"></script>')
content = content.replace('<script src="https://ajax.googleapis.com/ajax/libs/jquery/1.11.1/jquery.min.js"></script>\n    <script type="text/JavaScript" src="Texthidescript.js"></script>', '<script type="text/JavaScript" src="Texthidescript.js"></script>')

# Fix pull-right
content = content.replace('pull-right', 'float-end')

# Fix form-group
content = content.replace('class="form-group"', 'class="mb-3"')

with open('/workspace/StegIT/TextInImage.html', 'w') as f:
    f.write(content)
