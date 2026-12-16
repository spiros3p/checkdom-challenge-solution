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


def run_tests():
    cases = [
        # --- Output: "true" (correctly nested) ---
        ("<div><b><p>hello world</p></b></div>", "true"),
        ("<b></b>", "true"),
        ("<div><p>test</p><b>bold</b></div>", "true"),
        ("<em><i><b>text</b></i></em>", "true"),
        ("hello world", "true"),
        ("<div></div><p></p>", "true"),

        # --- Output: tag name (one tag is wrong) ---
        ("<div><i>hello</i>world</b>", "div"),
        ("<div><div><b></b></div></p>", "div"),
        ("<div>abc</div><p><em><i>test test test</b></em></p>", "i"),
        ("<em></em><em></em><p></b>", "p"),
        ("<b><i>text</i></p>", "b"),
        ("<p><b>bold</b></i>", "p"),

        # --- Output: "false" (more than one tag wrong) ---
        ("</div><p></p><div>", "false"),
        ("<div><p></b></i>", "false"),
        ("<b></i><i></b>", "false"),
        ("<div><b></i></p>", "false"),
    ]

    passed = 0
    for i, (inp, expected) in enumerate(cases, 1):
        result = checkDOM(inp)
        ok = result == expected
        if ok:
            passed += 1
        status = "✅" if ok else "❌"
        print(f"{status} Test {i}: \"{inp}\"")
        if not ok:
            print(f"   Expected: \"{expected}\", Got: \"{result}\"")
    print(f"\n{passed}/{len(cases)} passed")

run_tests()   