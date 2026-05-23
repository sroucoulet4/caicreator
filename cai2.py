import time, os, pyperclip

def checkCont(msg):
    options = ["y", "n"]
    while True:
        ans = input(msg + "\n(y or n)\n> ").lower()
        if ans in options:
            return ans
        else:
            print("Invalid input.")

def doubleCheckInput(msg, custom):
    output = ""
    while True:
        output = input(msg + "\n> ")
        print("You entered [{0}].".format(output))
        if custom:
            print("WARNING: Once you confirm, you won't be able to edit this again until you get the text to copy at the end.")
        if checkCont("Does that look good?") == "y":
            return output

def getSpecs(prop):
    # print(prop)
    specs = []
    moreVals = "y"

    while moreVals == "y":
        clr()
        print("Overview:")
        print("\t" + prop["name"])
        try:
            print("\t e.g. " + prop["help"])
        except:
            pass

        for s in specs:
            print("\t - " + s)
        if len(specs) == 0:
            print("\t ((specifiers show up here. this property has none right now))")
        print()

        newspec = doubleCheckInput("Add a specifier", False)

        specs.append(newspec)

        moreVals = checkCont("Want to add another specifier?")
    return specs

def finalConfirm(prop, specs, section):
    global masterlist

    finaldict = {"property": prop, "specifiers": specs}

    clr()

    print("Final overview:")
    print("\t" + finaldict["property"])
    for s in finaldict["specifiers"]:
        print("\t - " + s)
    print("WARNING: confirming means you won't be able to edit it again until you get the text to copy at the end.")
    # time.sleep(3)
    if checkCont("Does that look OK? Saying no will restart the current property entirely.") == "y":
        wait = 2
        if section == "general":
            masterlist[section].append(finaldict)
            print("Confirmed. Adding to general properties.")
        else: #if not general, assume character
            print("Confirmed.")
            if section.lower() not in masterlist["characters"]:
                masterlist["characters"][section.lower()] = []
                print("Created {0}'s list of properties.".format(section))
                wait += 2
            masterlist["characters"][section.lower()].append(finaldict)
            print("Adding to {0}'s properties.".format(section))

        time.sleep(wait)
        clr()
        return True
    else:
        return False

def clr():
    os.system('cls' if os.name == 'nt' else 'clear')    

    
#=================================================
masterlist = {"general": [], "characters": {}, "dialogue": []}

generalProps = "roleplay setting".split(" ")
gHelp = ["'adventure', 'romance' (genre)", "'medieval', 'magic', 'fantasy' (general world stuff)"]
charProps = "character age gender".split(" ")
cHelp = ["'lunara meril' (full name)", "'21'", "'female', 'girl'"]

print("hello! this script helps to make that detailed custom definition of a c.ai bot.")
print("in this script, I use some pretty specific terms that I came up with, so to help, here's what they mean\n")
print("[PROPERTY] refers to overall categories like 'appearance', 'personality', 'setting' that define your bot.\nIf you imagine this as filling out a character form, these are the questions.")
print()
print("[SPECIFIER] refers to what those properties are for your bot, such as 'shy', 'caring', 'optimistic' for 'personality'.\nIf you imagine this as filling out a character form, these are the answers. You can have as many as you want for each question/property.")
print("\nI have some examples sometimes. I write them like 'example', like you can see above, but you wouldn't enter the quotes.")
print("\nif none of that makes sense, maybe doing will help you get it, and if you mess up you can re-enter it. \nworst case scenario you gotta start over. nbd, i hope")
input("\nthat should cover it. hit enter to continue when you're ready.\n\n\t - Selene ")
clr()
i = 0
while i < len(generalProps):
    newGen = getSpecs({"name": generalProps[i], "help": gHelp[i]})
    if finalConfirm(generalProps[i], newGen, "general") == False:
        continue
    i += 1


firstchar = True
moreChars = "y"

while moreChars == "y":
    if firstchar:
        print("Character time!\nThis is the main character that the bot is acting as.\nKeep that in mind as you build up their characteristics.")
    newname = doubleCheckInput("What's your character's name?\n\tNote that this name is only used internally in this script to refer to this character's information. \n\tThe 'character' property is the name that will be exported into the copied text.", True)

    i = 0
    while i < len(charProps):
        newSpecs = getSpecs({"name": charProps[i], "help": cHelp[i]})
        if finalConfirm(charProps[i], newSpecs, newname) == False:
            continue
        i += 1
    moreChars = checkCont("Do you want to make another character?")
    if firstchar:
        firstchar = newname

clr()
print("That's all we have in our default list.")
customs = checkCont("Want to add any custom properties of your own?")

while customs == "y":
    clr()
    cat = "" #category
    while True:
        cat = input("Is it for the story in [general] or for a specific [character]?\nPlease enter 'general' or 'chars'\n> ").lower()
        if cat not in ["chars", "general"]:
            print("Invalid input.")
        else:
            break
    if cat == "chars":
        name = ""
        while True:
            print("List of characters:")
            for n in masterlist["characters"]:
                print("\t - "+n)
            cat = input("Which character is the custom property for?\n> ").lower()
            if cat not in list(masterlist["characters"].keys()):
                print("Please enter a valid name.")
            else:
                break
        print("Your property is character-specific for {0}.".format(cat))
    else:
        print("Your property is general and not for any specific character. (e.g. setting definition)")
    if checkCont("Is that right?\nAfter confirming, you won't be able to edit it again until you get the text to copy at the end.") == "n":
        continue
    
    clr()
    newProp = doubleCheckInput("What's the new property's name?\nNote: example dialogue for the main character is handled separately later.", True)

    if finalConfirm(newProp, getSpecs({"name":newProp}), cat) == False:
        continue
    
    customs = checkCont("Want to add another custom property?")
clr()
if checkCont("Want to add some example dialogue for your main character {0}?".format(firstchar)) == "y":
    while True:
        moreDg = "y"
        dg = []
        while moreDg == "y":
            print('Example format:\n{{char}}: *Her footsteps are feather-light, and she seems to know just where to place her feet to be silent.* "Shh. We want to avoid scaring it away."')
            print("Write it however you like. Just remember that references to the bot's self is {{char}} and references to the user are {{user}}.")
            dg.append(doubleCheckInput("Enter your dialogue.", False))
            moreDg = checkCont("Add more example dialogue?")
            clr()
        print("Dialogue you've entered:")
        for d in dg:
            print("\t" + d)
        if checkCont("Does it look good?") == "y":
            masterlist["dialogue"] = dg
            break
        

mo = "{[" #mo = Master Output

for i in range(len(masterlist["general"])):
    key = masterlist["general"][i]
    firstS = True
    mo+=key["property"]
    mo+="("
    for s in key["specifiers"]:
        if not firstS:
            mo += " + "
        mo += '"{0}"'.format(s)
        firstS = False
    mo += ")"
    if i < len(masterlist["general"]) - 1:
        mo += ", "
mo += "]"


for c in masterlist["characters"]:
    char = masterlist["characters"][c]
    mo += "["
    for i in range(len(char)):
        key = char[i]
        firstS = True
        mo+=key["property"]
        mo+="("
        for s in key["specifiers"]:
            if not firstS:
                mo += " + "
            mo += '"{0}"'.format(s)
            firstS = False
        mo += ")"
        if i < len(char) - 1:
            mo += ", "
    mo += "]"
mo += "}"

if len(masterlist["dialogue"]) > 0:
    for d in masterlist["dialogue"]:
        mo += " {0} ".format(d)

print("Everything is done. Here is what your output looks like:")
print(mo)
pyperclip.copy(mo)
input("I copied it to your clipboard for you. press enter to close, paste it into c.ai, and have a great day! :> ")