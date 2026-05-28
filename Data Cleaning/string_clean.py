# one method

import re
def clean_strings(strings):
     result = []
     for value in strings:
         value = value.strip()
         value = re.sub("[!#?]", "", value)
         value = value.title()
         result.append(value)
     return result

#-----------------------------------------------------------------------------------
# second method


def remove_punctuation(value):
    return re.sub("[!#?]", "", value)
clean_ops = [str.strip, remove_punctuation, str.title]
def clean_strings(strings, ops):
    result = []
    for value in strings:
        for func in ops:
         value = func(value)
         result.append(value)
    return result
clean_strings(states, clean_ops)

output:
['Alabama',
'Georgia',
'Georgia',
'Georgia',
'Florida',
'South Carolina',
'West Virginia']