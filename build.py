#!/usr/bin/env python3
"""Extract body content from existing Sparrow report and apply BWB styling."""

import re

SOURCE = "/Users/paulclarke/Dropbox/!accounts/clients/sparrow-carers/sparrow-seo-report.html"
OUTPUT = "/tmp/sparrow-seo-report/public/index.html"

with open(SOURCE, 'r') as f:
    html = f.read()

# Extract body content (between <body> and </body>)
body_match = re.search(r'<body>(.*?)</body>', html, re.DOTALL)
body_content = body_match.group(1).strip()

# Build the new HTML with BWB styling
output = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sparrow Carers — Website Audit & SEO Strategy | Black And White Boy</title>
  <meta name="description" content="Comprehensive website audit and SEO strategy for Sparrow Self-Employed Carers. Prepared by Paul Clarke, Black And White Boy.">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
{body_content}
</body>
</html>'''

with open(OUTPUT, 'w') as f:
    f.write(output)

print(f"Written {len(output):,} bytes to {OUTPUT}")
