---
title: Privacy policy
permalink: /privacy/
---

# Privacy policy: Ariadne Threadkit

Last updated: 10 December 2026

## The short version

Your notes stay on your computer. The app has no servers, no account of its
own, no tracking and no advertising. It connects to the internet only when you
choose to use Google Drive, OneDrive or Dropbox, and then only to that service,
and once a day to GitHub to see whether a new version is out. You can turn that
check off.

## Checking for a new version

- Once a day the app asks GitHub, where its releases are published, for the
  number of the newest version. You can turn this off in Settings, under AI and
  network, or check by hand with Check now.
- The request carries nothing about you, your notes or how you use the app. Like
  any website, GitHub sees your computer's internet address when it answers.
  GitHub's own privacy statement covers what it does with that.
- The app never downloads or installs anything by itself. When a new version
  is out it says so, and Download opens the release's page on GitHub in your
  browser.

## What the app keeps, and where

- Your notes, their attached files and your settings are kept in the app's own
  data folder on your computer, which only your user account can open.
- **Workspaces** are kept apart. Each has its own notes, files, search,
  suggestions, templates, backups and sign-ins, and none can see another.
- A workspace **locked with a passcode** is encrypted on your computer. The
  passcode is never stored. Without it, or the recovery key you saved, nobody
  can open that workspace, the publisher included.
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

## Backups

- **To a folder you choose:** the app writes a zip of your notes there. Backups
  can be locked with a password, which is kept in your computer's keyring.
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
- Sign-ins are kept in your computer's keyring, not in the notes.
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
- They are never sent to the publisher or to anyone else, and are not used for
  advertising.
- They are not used to train AI or machine-learning models.
- No person reads them.

Ariadne Threadkit's use and transfer of information received from Google APIs
adheres to the
[Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy),
including the Limited Use requirements.

## What the app never does

It never sends your notes, your files, or anything about how you use the app to
the publisher or anyone else. Links in notes open in your own browser.

## Changes

If this policy changes, the new version is posted on this page with a new date.

## Contact
Email: 1punkyape@gmail.com

Open an issue at
[github.com/abc232648-cloud/ariadne-threadkit/issues](https://github.com/abc232648-cloud/ariadne-threadkit/issues).
