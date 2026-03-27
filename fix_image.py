import re

with open('/workspace/StegIT/ImageInImage.html', 'r') as f:
    content = f.read()

# Fix ml-auto to ms-auto
content = content.replace('ml-auto', 'ms-auto')

# Remove double </footer>
content = content.replace('</footer>\n    </div>', '</div>')
content = content.replace('</footer>\n        </footer>', '</footer>')

# Fix onload="hideImage()"
content = content.replace('<section onload="hideImage()">', '<section>')
content = content.replace('<body style="background: url(&quot;assets/img/wp4472818-8192x8192-wallpapers.jpg&quot;);">', '<body style="background: url(&quot;assets/img/wp4472818-8192x8192-wallpapers.jpg&quot;);" onload="hideImage()">')

# Fix onclick="my"
content = content.replace('onclick="my"', 'id="downloadbutton"')

# Fix a tag href="id='stegimage'"
content = content.replace('<a href="id=\'stegimage\'" download=>', '<a id="downloadlink2" download="hidden_image.png">')

# Remove old bootstrap 3
content = content.replace('<link href="https://maxcdn.bootstrapcdn.com/bootstrap/3.3.6/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-1q8mTJOASx8j1Au+a5WDVnPi2lkFfwwEAa8hDDdjZlpLegxhjVME1fgjWPGmkzs7" crossorigin="anonymous">\n', '')
content = content.replace('<script src="bootstrap.min.js" integrity="sha384-0mSbJDEHialfmuBBQP6A4Qrprq5OVfW37PRR3j5ELqxss1yVqOtnepnHVP9aJ7xS" crossorigin="anonymous"></script>\n', '')

# Fix scripts order
content = content.replace('<script type="text/javascript" src="hideimage.js"></script>\n    <script src="assets/bootstrap/js/bootstrap.min.js"></script>', '<script src="assets/bootstrap/js/bootstrap.min.js"></script>\n    <script type="text/javascript" src="hideimage.js"></script>')

# Fix container
content = content.replace('<div class="row" style="padding-bottom: 20px">', '<div class="container">\n        <div class="row" style="padding-bottom: 20px">')
content = content.replace('        </div>\n\n\n\n\n\n\n\n    </section>', '        </div>\n        </div>\n\n\n\n\n\n\n\n    </section>')

# Fix footer
content = content.replace('          </div>\n        \n        </div>', '          </div>\n        </footer>\n    </div>')

# Add modal
modal_html = """
    <div class="modal fade" id="fullimgmodal" tabindex="-1" role="dialog" aria-labelledby="myModalLabel">
      <div class="modal-dialog modal-lg" role="document">
        <div class="modal-content">
          <div class="modal-header">
            <h4 class="modal-title" id="myModalLabel">Image</h4>
            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
          </div>
          <div class="modal-body" style="text-align: center">
            <span id="loadingspan"></span>
            <img id="viewimg" style="max-width: 100%">
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
          </div>
        </div>
      </div>
    </div>
"""
content = content.replace('<div class="footer-basic"', modal_html + '\n    <div class="footer-basic"')

with open('/workspace/StegIT/ImageInImage.html', 'w') as f:
    f.write(content)
