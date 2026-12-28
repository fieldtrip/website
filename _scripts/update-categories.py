#!/usr/bin/env python3
#
# This script will check all the categories in the frontmatter of the markdown 
# files in the site and update the corresponding YAML and markdown files 
# in the _data/categories/ and category/ directories.
#
# The script will walk the directory tree starting from the directory where it is
# located and will look for markdown files. If a file has a 'category' field in the
# frontmatter, it will add the file to the list of files for that category.
#
# Installation:
#   conda create -n website python==3.10
#   conda activate website
#   pip install python-frontmatter pyyaml
#
# Use as:
#   python _scripts/update-categories.py

import os
import frontmatter
import yaml

rootdir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)));
print(f"Updating categories in {rootdir}")

allcategories = {}

for (root,dirs,files) in os.walk(rootdir, topdown=True):
    for file in files:
        if os.path.splitext(file)[1] == '.md':
            page = frontmatter.load(os.path.join(root,file))
            if 'category' in page.keys() and 'title' in page.keys():
                categories = page['category']  # each item should belong to only a single category
                if type(categories) is not list:
                    categories = [categories]
                for category in categories:
                    if category not in allcategories:
                        allcategories[category] = []
                    item = {}
                    item['title'] = page['title']
                    item['link'] = os.path.join(root,file[:-3]) # minus the .md extension
                    item['link'] = item['link'].replace(rootdir, '')
                    allcategories[category].append(item)

for category in allcategories:
    allcategories[category].sort(key=lambda x: x['link'])

# remove the files for categories that are not used any more
for directory, extension in [('_data/categories', '.yml'), ('category', '.md')]:
    for file in os.listdir(f"{rootdir}/{directory}"):
        name, ext = os.path.splitext(file)
        if ext == extension and name not in [str(category) for category in allcategories]:
            os.remove(f"{rootdir}/{directory}/{file}")

# update the yaml files
for category in allcategories:
    with open(f"{rootdir}/_data/categories/{category}.yml", 'w') as file:
        yaml.dump(allcategories[category], file)

# update the markdown files
for category in allcategories:
    with open(f"{rootdir}/category/{category}.md", 'w') as file:
        file.write(f"---\nlayout: category\ncategory: {category}\n---\n")