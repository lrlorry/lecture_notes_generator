import re
import os

base_dir = '/Users/apple/github/lecture_notes_generator/source_projects/self_authored/hd-foundations'
main_file = os.path.join(base_dir, 'main.tex')

with open(main_file, 'r', encoding='utf-8') as f:
    main_content = f.read()

inputs = re.findall(r'\\input\{([^}]+)\}', main_content)

sec_idx = 0
for inp in inputs:
    if not inp.endswith('.tex'): inp += '.tex'
    filepath = os.path.join(base_dir, inp)
    if not os.path.exists(filepath): continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    content = re.sub(r'([^\\\%]|^)%.*$', r'\1', content, flags=re.MULTILINE)
    
    matches = re.finditer(r'\\(?:section|subsection)\*?\{([^}]+)\}', content)
    
    for m in matches:
        title = m.group(1)
        if "14" in title or "随机测量和结构几何会产生如此漂亮的配合" in title or "压缩感知与 RIP" in title:
            # wait, my regex didn't get chapter numbers last time, I kept track manually.
            pass
            
# Just search for "配合" or "RIP" or "Gordon" or "高斯高维".
import sys
for inp in inputs:
    if not inp.endswith('.tex'): inp += '.tex'
    filepath = os.path.join(base_dir, inp)
    if not os.path.exists(filepath): continue
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    if 'null space property' in content or 'Gordon' in content:
        print(f"Found in {inp}:")
        idx = content.find('null space property')
        if idx != -1:
            print(content[idx:idx+1500])
