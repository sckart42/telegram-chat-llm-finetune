import json

with open("result.json", encoding="utf-8") as f:
    data = json.load(f)
    rawmessages = data["messages"]

messages = []
for i in rawmessages:
    if i["type"] == "message" and not i.get("file", "") and not i.get("photo", "") and i["text"] or i.get("sticker_emoji", ""): # longest and most unreadable condition ever?
        if i.get("media_type") == "sticker":
            i["text"] = i["sticker_emoji"]
        messages.append(i)

text = []
x = 0
for i in messages:
    if x > 0 and messages[x]["from"] == messages[x-1]["from"]:
        text[-1] = text[-1] + " " + str(i["text"])
    else:
        text.append(str(i["text"]))

    x += 1
