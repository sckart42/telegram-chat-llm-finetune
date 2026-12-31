# telegram-chat-llm-finetune

This is a python script to convert telegram chats into data for LLM finetuning as a .jsonl file.

## Usage

1. Export your telegram chat(s) as "Machine-readable JSON". Deselect all attachments, an LLM can't train on them and the script doesn't support them.  
   <img width="354" height="472" alt="image" src="https://github.com/user-attachments/assets/3c7dcc6f-93a9-4b33-8990-92dee6d6b13b" />
2. Put the script (`jsonl.py`) in the same directory as result.json (the exported chat)
   
    The default path for that directory is `~/Downloads/Telegram Desktop/ChatExport_YYYY-MM-DD/` on linux and `C:\Users\<username>\Downloads\Telegram Desktop\ChatExport_YYYY-MM-DD\` on windows.
3. Run the script from that directory:
```
python jsonl.py
```
4. This will generate `train.jsonl` or append to it if it already exists in the directory the script is run from.
5. Move both the script and `train.jsonl` to the next chat export directory and repeat the process. This will append the new conversations to the old and expand on the data.

### Note:
If you run the script twice on the same chat, a duplicate of all conversations will be appended to the existing ones and your training data will repeat. Please delete `train.jsonl` before re-running the script.


## Syntax

The syntax of the produced .jsonl file is as follows:
```
User1: how are you?
User2: fine
User2: you?
User1: great
```
turns into
```jsonl
{"text": "how are you?\nfine you?\ngreat\n"}
```

- Each line is a "conversation". A conversation is a sequence of messages (or a single message if someone was left on read) with pauses no longer than 50 minutes; if there was a pause longer than 50 minutes, a new conversation is assumed. 
- Messages from different people in a conversation are separated by a line break (`\n`). Messages from the same person in a conversation are separated by a space and are interpreted as a single message.
   - Actual line breaks in messages are replaced with a regular space.
- Conversations end with a line break (`\n`).
- Messages with attachments are skipped, the caption doesn't get added to the data. Links are stripped, unless it's a hyperlink, in which case, the text of the hyperlink is added to the data as plain text.
  - An exception to the rule above: stickers aren't skipped and instead are turned into their sticker emoji. If a sticker doesn't have a corresponding emoji, it will be skipped.
- Forwarded messages are added as messages coming directly from the person forwarding them.

You can change the length of the pause that defines a new conversation by entering the new length in seconds in place of the two `3000`s in the code.
