# checkDOM challenge for Odoo
# https://github.com/salimt/CheckDOM-Challenge-Assignment
# submittion from Spyridon Peppas https://github.com/spiros3p
# for the role SW developer

TAGS_EXPECTED = ['i', 'b', 'em', 'div', 'p']

def tokenizer(str):
  tags = []
  
  for i, char in enumerate(str):
      
    #   find first opening <
    if char != "<":
        continue
    
    # found opening (i), now closing idx
    tagName = ''
    closingIdx = i+1
    for y in range(closingIdx, len(str)):
        if str[y] == ">":
            closingIdx = y
            break
    # check if inner contains '/' char
    closingTag = True if str[i+1] == '/' else False
    # for name skip the / char
    tagName = str[i+2:closingIdx] if closingTag else str[i+1:closingIdx]
    
    if tagName not in TAGS_EXPECTED:
        continue
    
    tags.append({"name": tagName, "closing": closingTag})
    
  return tags

def isCorrectOrder(tags):
    
    total = len(tags)
    
    # first check total Qty
    if total % 2 != 0:
        return "false"
    
    # LIFO stack - closing ones should meet their opening at the end of the stack
    stack = []
    count = 0
    toFix = None
    invalid = False
    for i, tag in enumerate(tags):
        # add opening tag
        if tag['closing'] is False:
            stack.append(tag)
        # if empty and is closing - failled (could fail totally and skip loop but well)
        if len(stack) == 0 and tag['closing'] is True:
            invalid = True
            continue
        # matching - correct path
        if tag['closing'] is True and tag['name'] == stack[-1]['name']:
            stack.pop()
        # 
        elif tag['closing'] is True and tag['name'] != stack[-1]['name']:
            toFix = stack.pop()
            count += 1
    
    res = "true"
    if count == 1 and len(stack) == 0:
        res = toFix['name']
    elif len(stack) or count or invalid: 
        res = "false"
    return res

def checkDOM(str):
    # find each open/close tag in right seq
    tags = tokenizer(str)
    # check correct order or one fix
    str = isCorrectOrder(tags)
    return str


if __name__ == "__main__":
    import unittest

    unittest.main(module="test_main", verbosity=2)   