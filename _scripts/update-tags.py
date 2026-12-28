#!/usr/bin/env python3
#
# This script will check all the tags in the frontmatter of the markdown 
# files in the site and update the corresponding YAML and markdown files 
# in the _data/tags/ and tag/ directories.
#
# The script will walk the directory tree starting from the directory where it is
# located and will look for markdown files. If a file has a 'tags' field in the
# frontmatter, it will add the file to the list of files for that tag.
#
# Installation:
#   conda create -n website python==3.10
#   conda activate website
#   pip install python-frontmatter pyyaml
#
# Use as:
#   python _scripts/update-tags.py

import os
import frontmatter
import yaml

rootdir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)));
print(f"Updating tags in {rootdir}")

alltags = {}

for (root,dirs,files) in os.walk(rootdir, topdown=True):
    for file in files:
        if os.path.splitext(file)[1] == '.md':
            page = frontmatter.load(os.path.join(root,file))
            if 'tags' in page.keys() and 'title' in page.keys():
                tags = page['tags']
                if type(tags) is not list:
                    tags = [tags]
                for tag in tags:
                    if tag not in alltags:
                        alltags[tag] = []
                    item = {}
                    item['title'] = page['title']
                    item['link'] = os.path.join(root,file[:-3]) # minus the .md extension
                    item['link'] = item['link'].replace(rootdir, '')
                    alltags[tag].append(item)

for tag in alltags:
    alltags[tag].sort(key=lambda x: x['link'])

# remove the files for tags that are not used any more
for directory, extension in [('_data/tags', '.yml'), ('tag', '.md')]:
    for file in os.listdir(f"{rootdir}/{directory}"):
        name, ext = os.path.splitext(file)
        if ext == extension and name not in [str(tag) for tag in alltags]:
            os.remove(f"{rootdir}/{directory}/{file}")

# update the yaml files
for tag in alltags:
    with open(f"{rootdir}/_data/tags/{tag}.yml", 'w') as file:
        yaml.dump(alltags[tag], file)

# update the markdown files
for tag in alltags:
    with open(f"{rootdir}/tag/{tag}.md", 'w') as file:
        file.write(f"---\nlayout: tag\ntag: {tag}\n---\n")