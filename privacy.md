---
title: Privacy policy
description: How Ariadne Threadkit keeps your notes on your computer, when it connects to the internet, and how encryption works.
permalink: /privacy/
layout: default
prose: true
thread_spine: true
---

# Privacy policy: Ariadne Threadkit

Last updated: 27 December 2026

## The short version

Your notes stay on your computer. The app has no servers, no account of its
own, no tracking and no advertising. It connects to the internet only:

- when you choose to use Google Drive, OneDrive or Dropbox, and then only to
  that service
- once a day, to ask GitHub whether a new version is out (you can turn this off)
- when you choose to download one of Threadkit's models

Settings ▸ AI and network lists every connection the app made since it started.

One feature can let your notes leave your computer through another program:
**Share with AI tools**. It's off unless you turn it on.

## Checking for a new version

- Once a day the app asks GitHub, where its releases are published, for the
  number of the newest version. You can turn this off in Settings, under AI and
  network, or check by hand with Check now.
- The request carries nothing about you, your notes or how you use the app. Like
  any website, GitHub sees your computer's internet address when it answers.
  GitHub's own privacy statement covers what it does with that.
- The app never downloads or installs a new version by itself. When one
  is out it says so, and Download opens the release's page on GitHub in your
  browser.

## Threadkit's models

- They're downloaded only when you pick a size or a writer, at first start or
  in Settings ▸ Threadkit. Skip, or Words only, downloads nothing.
- They come from the app's own GitHub release page, or from Hugging Face if
  GitHub can't be reached. Each file is checked against a fixed checksum
  before it's used, and the download is listed in Settings ▸ AI and network.
  The requests carry nothing about you or your notes; like any website, GitHub
  or Hugging Face sees your computer's internet address.
- The models then run only on your computer. They never see secrets (each is
  replaced with `[REDACTED]` first) or notes marked **Unthread**, which Ask and Linked notes skip too.
- What they work out from your notes is kept in the same notes database, so a
  workspace that's encrypted keeps it encrypted too. Deleting a note for good wipes it.
- Deleting a model in Settings removes its files; you can download it again.

| Model | Size | Made by | Licence |
| --- | --- | --- | --- |
| Granite Embedding 97M multilingual R2 (meaning) | about 90 MB | IBM | Apache 2.0 |
| Multilingual reranker small (ranking) | about 240 MB | Horizon Labs | Apache 2.0 |
| Qwen3.5 0.8B, Q8 (smaller writer) | about 810 MB | Alibaba Qwen team | Apache 2.0 |
| Qwen3.5 2B, Q4_K_M (stronger writer) | about 1.3 GB | Alibaba Qwen team | Apache 2.0 |
| ONNX Runtime (runs the first two) | about 20 MB | Microsoft | MIT |

## Share with AI tools

- This lets an AI app on your computer, such as Claude Desktop or Cursor, read
  the notes of one workspace. It's off until you turn it on in Settings ▸
  Threadkit, one workspace at a time.
- The AI app can list, search and read notes. It can't change them.
- Left out: secrets the app recognises (each is replaced with `[REDACTED]`),
  notes marked **Unthread**, and notes in the Trash. A workspace with a passcode
  is never shared.
- Ariadne sends nothing over the internet for this. But **the AI app may send
  what it reads to its own online service**, under that service's privacy
  policy. Share only a workspace you're happy for it to see.
- Turn the switch off and it can't read any more. What it already read isn't
  called back.

## What the app keeps, and where

- Your notes, their attached files and your settings are kept in the app's own
  data folder on your computer, which only your user account can open.
- **Workspaces** are kept apart. Each has its own notes, files, search,
  suggestions, templates, backups and sign-ins, and none can see another.
- **A workspace is encrypted on your computer once you choose it:** either
  Encrypt this workspace, which the app offers when it starts, or Lock with a
  passcode. Until then its notes are ordinary files, and anyone who can use your
  computer account or copy the folder can read them.
- **Encrypted without a passcode,** it opens by itself on your computer. The key
  is sealed to this computer and your account on it (by Windows, or by the system
  keyring on Linux). A copied folder can't be read elsewhere, but someone using
  your unlocked computer can open it.
- **Encrypted with a passcode,** it also needs that passcode. The passcode is
  never stored.
- **The recovery key** is shown to you once and never sent anywhere. It opens the
  workspace on another computer, or after the computer is reset. If you lose
  every way in, nobody can open that workspace, the publisher included.
- Encrypting a workspace without a passcode first makes a safety copy of the
  notes, itself encrypted. The app deletes it after 14 days.
- Beside an encrypted workspace, a small file that isn't encrypted holds the
  dates and times of your task reminders, without the tasks' names.
- **Word suggestions** are worked out on your computer from the notes in the
  open workspace. Nothing is sent anywhere. Secrets are never suggested.
- **Secrets** (keys, tokens, passwords) are blurred on screen if you choose.
  They are left out of files you save unless you choose to keep them.
- **Copying a note** puts its text on your computer's clipboard, where other
  apps and the clipboard history can read it. Secrets are left out. If you
  chose to keep secrets, the app asks before copying any.
- **Dragging a note out** of the list writes it as a .md file in your
  computer's temp folder, so File Explorer or another app can take it. That
  copy is not encrypted. It is deleted after two minutes, or when the app next
  starts. Secrets are left out of it unless you chose to keep them.

- **Opening an attached file in another program** (Word, for example) puts an
  ordinary copy, not encrypted, in the app's private folder while you work on
  it. Done, locking or switching the workspace brings your changes back and
  removes the copy.
- The names you give your workspaces aren't encrypted.

## Backups

- **To a folder you choose:** the app writes a zip of your notes there. Backups
  can be locked with a password. A backup made without one isn't encrypted, even
  if the workspace is. A workspace with a passcode only makes locked backups.
- **The backup password** is kept inside the workspace if it's encrypted,
  otherwise in your computer's keyring.
- **To Google Drive, OneDrive or Dropbox,** only if you turn it on. This uses a
  separate sign-in with the narrowest access that can save a file: only the app's
  own files or folder there. The app removes its own old backups to keep the
  number you chose. Nothing else in your account is touched.

## Importing from Google Drive, OneDrive or Dropbox

- You sign in on the service's own page, in your browser. The app never sees
  your password.
- The access the app asks for is read-only. For Dropbox and OneDrive it can
  list your folders and download the files you pick. For Google Drive you pick
  the files on Google's own page, and the app gets only those. It can't change,
  delete or share anything.
- Sign-ins are kept inside the workspace if it's encrypted, otherwise in your
  computer's keyring. They are never in the notes.
- To show which account is signed in, the app keeps a shortened form of the
  account's email address (for example ali*****@gmail.com) on your computer.
- Signing out asks the service to cancel the sign-in, where the service allows
  it, and removes the sign-in from your computer. You can also remove the app's
  access in your Google, Microsoft or Dropbox account settings.

## Google user data

The app uses these Google Drive permissions:

| Permission | What the app does with it |
| --- | --- |
| `drive.file` | Import: downloads only the files you pick on Google's own picker page, to make them notes on your computer. Backups: saves your backups and removes the app's own old backups. It can't see your other files. |

- Files downloaded from Google Drive go only to your computer.
- The app never sends them to the publisher or to anyone else, and they are not
  used for advertising. If you turn on Share with AI tools, the AI app you chose
  can read notes made from them, like your other notes in that workspace.
- The app and its publisher don't use them to train AI or machine-learning models.
- No person reads them.

Ariadne Threadkit's use and transfer of information received from Google APIs
adheres to the
[Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy),
including the Limited Use requirements.

## What the app never does

It never sends your notes, your files, or anything about how you use the app to
the publisher. It sends them to nobody else either, apart from the backups you
choose to keep in your own cloud account. What an AI app does with notes you
share with it is covered above. Links in notes open in your own browser.

## Changes

If this policy changes, the new version is posted on this page with a new date.

## Contact
Email: 1punkyape@gmail.com

Open an issue at
[github.com/abc232648-cloud/ariadne-threadkit/issues](https://github.com/abc232648-cloud/ariadne-threadkit/issues).
