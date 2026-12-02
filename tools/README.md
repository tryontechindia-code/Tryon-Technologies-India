Regenerate the site (optional, needs Python 3):
  cd tools && python3 mk_i18n.py && python3 build.py --site-url https://USERNAME.github.io/REPO
Note: build.py writes into ../ (the site root). Edit translations in strings.py.
