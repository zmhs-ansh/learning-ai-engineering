def load_text(filepath:str)->str:
    with open(filepath,'r',encoding='utf-8') as f:
        return f.read()
raw_text=load_text('messy_practice.txt')

import re
def clean_text(text:str)->str:
    