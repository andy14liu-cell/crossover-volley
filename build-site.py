# Makes index.html (the GitHub Pages website) from crossover-volley.html (the file we edit).
# The website version adds what a normal web page needs on its own: a doctype, the phone
# viewport, and the "Add to Home Screen" settings so iPhone/Android open it full screen.
# Run:  python build-site.py
import io, os

here = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(here, 'crossover-volley.html'), encoding='utf-8').read()
src = src.replace('<meta charset="utf-8">\n', '', 1)

head = '''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="跨界排球：2 對 2 排球，加上倒掛金鉤、灌籃、高爾夫等各種運動招式。">
<meta name="theme-color" content="#12162b">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="跨界排球">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="icon-180.png">
'''
out = head + src + '\n</html>\n'
io.open(os.path.join(here, 'index.html'), 'w', encoding='utf-8', newline='\n').write(out)
print('index.html', len(out))
