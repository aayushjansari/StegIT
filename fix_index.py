import re

with open('/workspace/StegIT/index.html', 'r') as f:
    content = f.read()

# Fix ml-auto to ms-auto
content = content.replace('ml-auto', 'ms-auto')

# Remove double </footer>
content = content.replace('</footer>\n        </footer>', '</footer>')

# Remove empty <h2> and <p>
content = re.sub(r'<h2 class="text-center"></h2>\s*', '', content)
content = re.sub(r'<p class="text-center"></p>\s*', '', content)

# Fix buttons
content = content.replace('style="background: var(--bs-red);color: #000000;font-family: \'Source Code Pro\', monospace;font-weight: bold;margin-right: 10px;transform: scale(1);"', 'style="background: var(--bs-red);color: #000000;font-family: \'Source Code Pro\', monospace;font-weight: bold;margin-right: 10px;"')
content = content.replace('style="background: var(--bs-blue);color: black;font-family: \'Source Code Pro\', monospace;font-weight: bold;margin-right: 10px;transform: scale(1);"', 'style="background: var(--bs-blue);color: black;font-family: \'Source Code Pro\', monospace;font-weight: bold;margin-right: 10px;"')

with open('/workspace/StegIT/index.html', 'w') as f:
    f.write(content)
