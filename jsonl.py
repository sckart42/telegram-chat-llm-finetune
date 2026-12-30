import json

with open("result.json", encoding="utf-8") as f:
    data = json.load(f)
    rawmessages = data["messages"]

messages = []
for i in rawmessages:
    if isinstance(i["text"], list):
        a = ""
        for p in i["text"]:
            if isinstance(p, str):
                a += p
            elif p.get("text", "") and p["type"] != "link":
                a += p["text"]
        i["text"] = a
    i["text"] = i["text"].replace("\n", " ")

    if i["type"] == "message" and not i.get("file", "") and not i.get("photo", "") and i["text"] or i.get("sticker_emoji", ""): # longest and most unreadable condition ever?
        if i.get("media_type") == "sticker":
            i["text"] = i["sticker_emoji"]
        messages.append(i)

text = []
x = 0
for i in messages:
    if x > 0 and i["from"] == messages[x-1]["from"] and int(messages[x]["date_unixtime"]) - 3000 < int(messages[x-1]["date_unixtime"]):
        text[-1][-1] = text[-1][-1] + " " + i["text"]
    elif x > 0 and i["from"] != messages[x-1]["from"] and int(messages[x]["date_unixtime"]) - 3000 < int(messages[x-1]["date_unixtime"]):
        text[-1].append(i["text"])
    else:
        text.append([i["text"]])

    x += 1



with open("train.jsonl", "a", encoding="utf-8") as f:
    for i in text:
        line = {"text": "\n".join(i) + "\n"}
        f.write(json.dumps(line, ensure_ascii=False) + "\n")
