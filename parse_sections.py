import re
import os

base_dir = '/Users/apple/github/lecture_notes_generator/source_projects/self_authored/hd-foundations'
main_file = os.path.join(base_dir, 'main.tex')

with open(main_file, 'r', encoding='utf-8') as f:
    main_content = f.read()

inputs = re.findall(r'\\input\{([^}]+)\}', main_content)

sec_idx = 0
for inp in inputs:
    # Ensure extension
    if not inp.endswith('.tex'):
        inp += '.tex'
    
    filepath = os.path.join(base_dir, inp)
    if not os.path.exists(filepath):
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Find all sections and subsections in order
    # Removing comments first
    content = re.sub(r'([^\\\%]|^)%.*$', r'\1', content, flags=re.MULTILINE)
    
    matches = re.finditer(r'\\(section|subsection|subsubsection)\*?\{([^}]+)\}', content)
    
    for m in matches:
        level = m.group(1)
        title = m.group(2)
        if level == 'section':
            sec_idx += 1
            subsec_idx = 0
            print(f"Section {sec_idx}: {title}")
        elif level == 'subsection':
            subsec_idx += 1
            if sec_idx == 14 and subsec_idx == 6:
                print(f"FOUND 14.6: {title}")
                # Print next 500 chars to get context
                start_pos = m.end()
                print(content[start_pos:start_pos+500])
            print(f"  Subsection {sec_idx}.{subsec_idx}: {title}")

