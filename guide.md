---
title: User guide
description: Complete user guide for Ariadne Threadkit, covering writing, Threadkit memory, secrets, encryption, workspaces, backups and keyboard shortcuts.
permalink: /guide/
layout: default
---

<div class="guide-shell">
  <aside class="guide-rail" aria-label="Guide contents">
    <div class="guide-search-wrap" id="guide-search-desktop">
      <label class="guide-search-label" for="guide-q">Search headings</label>
      <input class="guide-search" id="guide-q" type="search" placeholder="Filter sections…">
      <div class="guide-search-empty" id="guide-empty" hidden>
        <span id="guide-empty-text">No heading matches.</span><br>
        <button type="button" id="guide-clear">Clear search</button>
      </div>
    </div>
    <ul class="guide-toc-list" id="guide-toc">
        <li><a href="#getting-started">Getting started</a></li>
        <li><a href="#the-window">The window</a></li>
        <li><a href="#writing">Writing</a></li>
        <li><a href="#code-blocks-and-technical-writing">Code blocks and technical writing</a></li>
        <li><a href="#organising-notes">Organising notes</a></li>
        <li><a href="#templates-and-snippets">Templates and snippets</a></li>
        <li><a href="#finding-things">Finding things</a></li>
        <li><a href="#threadkit">Threadkit</a></li>
        <li><a href="#security-tools">Security tools</a></li>
        <li><a href="#secrets">Secrets</a></li>
        <li><a href="#files-read-edit-and-open-in-their-programs">Files: read, edit, and open in their programs</a></li>
        <li><a href="#saving-printing-export-and-import">Saving, printing, export and import</a></li>
        <li><a href="#workspaces-and-the-passcode-lock">Workspaces and the passcode lock</a></li>
        <li><a href="#backups">Backups</a></li>
        <li><a href="#settings">Settings</a></li>
        <li><a href="#keyboard-shortcuts">Keyboard shortcuts</a></li>
        <li><a href="#questions">Questions</a></li>
    </ul>
  </aside>

  <details class="guide-mobile-toc" id="guide-mobile-toc">
    <summary>Guide contents &amp; search</summary>
    <div class="guide-search-wrap" style="margin-top:12px;">
      <label class="guide-search-label" for="guide-q-mobile">Search headings</label>
      <input class="guide-search" id="guide-q-mobile" type="search" placeholder="Filter sections…">
      <div class="guide-search-empty" id="guide-empty-mobile" hidden>
        <span id="guide-empty-text-mobile">No heading matches.</span><br>
        <button type="button" id="guide-clear-mobile">Clear search</button>
      </div>
    </div>
    <ul id="guide-toc-mobile">
        <li><a href="#getting-started">Getting started</a></li>
        <li><a href="#the-window">The window</a></li>
        <li><a href="#writing">Writing</a></li>
        <li><a href="#code-blocks-and-technical-writing">Code blocks and technical writing</a></li>
        <li><a href="#organising-notes">Organising notes</a></li>
        <li><a href="#templates-and-snippets">Templates and snippets</a></li>
        <li><a href="#finding-things">Finding things</a></li>
        <li><a href="#threadkit">Threadkit</a></li>
        <li><a href="#security-tools">Security tools</a></li>
        <li><a href="#secrets">Secrets</a></li>
        <li><a href="#files-read-edit-and-open-in-their-programs">Files: read, edit, and open in their programs</a></li>
        <li><a href="#saving-printing-export-and-import">Saving, printing, export and import</a></li>
        <li><a href="#workspaces-and-the-passcode-lock">Workspaces and the passcode lock</a></li>
        <li><a href="#backups">Backups</a></li>
        <li><a href="#settings">Settings</a></li>
        <li><a href="#keyboard-shortcuts">Keyboard shortcuts</a></li>
        <li><a href="#questions">Questions</a></li>
    </ul>
  </details>

  <article class="guide-body page-prose" markdown="1">
# Ariadne Threadkit — user guide

Ariadne Threadkit is an offline notepad for technical and security work. It works
like a normal notepad, but it also recognises commands, errors, code and secrets
in what you write, remembers what you did before, and saves notes in the file
types other people use.

Everything stays on your computer. There is no account, and nothing is sent
anywhere unless you choose to (for example to sign in to cloud storage, when
that is set up).

Every shortcut: press **Ctrl+/** in the app, or see [Keyboard shortcuts](#keyboard-shortcuts) below.

## Getting started

**Install (Linux, Debian/Ubuntu):**

```bash
sudo apt install ./"Ariadne-Threadkit_0.23.3_amd64.deb"
```

It appears in the applications menu as **Ariadne Threadkit** (under Office).
Installing it replaces the older "Techie Notes" and "Technical Notepad"
packages, and your notes are kept: the app moves `~/.technical-notepad` to
`~/.ariadne-threadkit` the first time it starts.

The first time it starts, a short **Welcome** note shows what the app does as you
write. Delete it whenever you like; it doesn't come back.

**First steps:**

1. Start typing. The note saves itself as you go (the footer says *Saved*).
2. The first line becomes the note's name until you rename it (**F2**).
3. Press **Ctrl+K** and type what you want to do: every action can be found there.

There is no Save button for the note itself: it is always saved. **Save as**
is only for making a file (PDF, Word…) to give to someone.

---

## The window

| Part | What it is |
| --- | --- |
| **Note list** (left) | Your workspace, quick actions, projects, and your notes. Hide or show it with **Ctrl+Shift+B** |
| **Tabs** (top) | Each open note has a tab. **Ctrl+T** new tab, **Ctrl+W** close, **Ctrl+Shift+T** reopen, **Ctrl+Tab** next. Drag a tab to move it; right-click for Close other tabs and Close tabs to the right. When there are more tabs than fit, arrows at either end show the hidden ones |
| **Top bar** (right of the tabs) | Save as, Split, Threadkit, the note's ⋯ menu and Settings |
| **Toolbar** | Insert, Tools, formatting, headings, lists, code block, attach and side note |
| **The note** | Where you write |
| **Footer** | Save state, and the word and character count (of the selection, when you select) |

The window opens at a comfortable size whatever your screen's scaling, and
reopens at the size you left it (maximised too). In a narrow window, **Settings ▸ Appearance ▸
When the window is narrow** chooses how the top of the app fits: **Fold extra
buttons into ⋯** (the default: the toolbar stays one row and the rest is under
⋯ More; Split and Threadkit move into the note's ⋯ menu; a narrow note list keeps
Open file in its ▾ menu) or **Show every button, as icons**. Either way the +
for a new tab and the open tab's × stay in view.

**Split view:** press **Ctrl+\\** or **Split** for two notes side by side, and again for
one note. **F6** moves between them. Drag the line in the middle to resize, or
double-click it to even it out. Without the mouse: **Ctrl+K ▸ Resize split with
keys**, then the arrow keys. With a file or panel open, both notes stay beside
it when the window has room (an open file narrows to make room). Without room, the panel takes the other note's
place, or, if you press Split while it's open, steps aside until you're back on
one note. The layout comes back after a restart.

**Already open:** opening a note that's already open (a link, a search hit, the
list) takes you to it, in whichever pane it's in, and that pane glows once. A
search hit also scrolls its line into view and marks it for a moment.

**Focus mode:** **F11** hides everything but the note.

**Windows that open on top** (Settings, Backups, Trash and the rest) all close
the same way: the **×** in the top-right corner, **Esc**, or a click outside.

**Text size:** **Ctrl+=** (or **Ctrl +**) and **Ctrl+-** change the note you're in, and it keeps
that size next time; in a split, only that side. **Ctrl+0** puts it back to the usual size, which you set in
Settings ▸ Text size for every other note. Every step shows, in Page view too.

---

## Writing

### Formatting

Select text, then:

- **B** / **I** / **U** in the toolbar, or **Ctrl+B**, **Ctrl+I**, **Ctrl+U**.
- **A ▾** (next to Underline) for **text colour**, **highlight**,
  strikethrough and inline code. Colours show as swatches.
- **Back to normal text** (next to **A ▾**, or **Ctrl+Space**) takes styles away,
  and turns code blocks and code lines in the selection into plain writing, as one
  step to undo. Lines set back this way are never marked as code again.
- **Right-click** in the note: the row of buttons at the top of the menu has
  normal text, headings, bold, italic, lists, checklist and link.
- **Heading button** (H) makes the line a heading; its arrow ▾ has Large, Small and
  Smaller heading, **Quote** and **Normal text** (or **Ctrl+Alt+1 / 2 / 3**,
  **Ctrl+Alt+0**, or type **#**, **##**, **###** or **>** and a space at a line's start).
  The button then gives the level you last picked. List and numbered list buttons
  are next to it.

### Insert

Click **+ Insert**, or type **/** at the start of a line (only at the start, so
paths such as `cd /tmp` never open it):

- **Table**, **Checklist**, **Code block**, **Callout** (Note, Tip, Important,
  Warning, Danger, Success — click the label to change it), **Toggle** (a section
  that folds away)
- Headings, lists, quote, divider
- **Link**, **Link to a note** (`[[Note name]]`), **Today's date**, **Time (UTC)**
- **Picture or file**, **Your snippets**; **Page break** and **Template** are in
  the **/** menu and **Ctrl+K**

### Page view

⋯ ▸ **Page view** shows the note as sheets of paper, each page on full A4 (or
Letter) sheets. It's off until you turn it on, and each note keeps its own
choice. Nothing in the note changes; **Leave Page view** goes back.

- **Ctrl+Enter**, or the **New page** button in the toolbar (shown in Page view
  only), starts a new page at the cursor (in a checklist it ticks the item
  instead; in a code block the page starts after the block). It does so in the
  usual view too, where a page break is a dashed line.
- **Moving a page:** in the **Outline** (**Ctrl+Shift+O**), drag a page to its
  new place, or select it and press **Alt+↑** / **Alt+↓**. Click a page to go to it.
- **Alt+↑** / **Alt+↓** in the note moves one line or block, past a page's edge too.
- When a sheet is full, the next one starts by itself. Sheets are numbered 1, 2,
  3…, and the Outline uses the same numbers ("Pages 2–3" for a page that fills two).
  A long table goes on between two rows, a long code block between two lines;
  paragraphs and list items move whole, and a heading stays with its text.
- A PDF or printout has the same pages as the sheets on screen.
- A code block split over sheets is still one block: **Copy**, **Ctrl+A**,
  **Plain text** and **Delete** take all of it.
- In a narrow window the whole sheet is shown smaller, so lines break as on paper.
  **Ctrl+=** zooms in from there, as in Word: a sheet wider than the window
  scrolls sideways (only in Page view; the usual view never does).
  Paper and margins are in ⋯ ▸ **Page and document settings…**.

### Tables

- Insert ▸ Table, or paste cells from a spreadsheet or a Markdown table.
- **Tab** in the last cell adds a row. The small **+** at the table's edges
  adds a row or a column.
- **Ctrl+A** picks the cell's text first; pressed again, the whole note.
- **Moving rows and columns:** with the cursor in a table, a grip (six dots)
  shows beside its row and above its column. Drag a grip to move that row or
  column; a line shows where it goes. From the keyboard: **Alt+↑** / **Alt+↓**
  move the row, **Alt+←** / **Alt+→** the column (or press the arrow keys on a
  grip). Single cells don't move.
- **Column width:** drag a column's right edge, or press **Alt+Shift+←** /
  **Alt+Shift+→**. A table wider than the note scrolls on its own.
- Cells copied from a spreadsheet and pasted into a table fill it from the
  cursor's cell on, adding rows and columns as needed.
- While the cursor is in a table, the toolbar shows **Row above**, **Row below**,
  **Column left**, **Column right**, and a table menu with **Header row on/off**,
  **Delete row**, **Delete column** and **Delete table**.

### Links

Web and mail addresses become links as you type. Clicking one shows the full
address with **Open**, **Copy**, **Edit** and **Remove**; Open uses your browser,
never the app. Only http, https and mailto links are allowed.

`[[Another note]]` links to a note in the same workspace; that note shows
"Linked from" at the bottom.

**Linked**, the line under the note, shows the notes linked to it: first the
ones whose `[[links]]` point here, then the ones Threadkit links (point at one
to see why). Click one to open it; **×** on a Threadkit link means *not linked*,
and it won't be suggested here again. **+N more** opens them all in Threadkit.

### Pictures and files

Paste, drag in, or **Ctrl+Shift+A**. Any file type, up to 100 MB each.
Pictures show in the note; other files show as a card with their type and size.
To resize a picture, drag a handle on its sides or bottom corners (it keeps its
shape, up to the note's width). Double-click a handle for its own size again;
**Ctrl+Z** undoes. The size goes into Word, web page and PDF files too.
Click one to open it in a side panel; see [Files](#files-read-edit-and-open-in-their-programs)
for what you can do there. Files are only looked at, never run.

### Side notes (comments)

Select text, then **right-click ▸ Add side note** (or press **Ctrl+Shift+M**, or
the **Side note** button in the toolbar) to pin a note to it. Point at the highlighted text to preview, click to edit, resolve or
delete. The toolbar counts open side notes and lists them. They export as Word
comments, Markdown footnotes, or numbered notes.

### Emoji

**Right-click ▸ Insert emoji…**, **Insert ▸ Emoji…** or **Ctrl+K ▸ Insert emoji…** opens a
small picker. Type to search (for example *check*, *bug*, *lock*), then click
one or press **Enter** for the first match. The ones you use most show first
under *Recent*. It's also in the commands list (**Ctrl+K**).

### Special characters (Linux)

Linux's own **Ctrl+Shift+U** enters a character by its code: press it, type
the code (for example **e9** for é), then **Space** or **Enter** (with ibus
running, **Enter**; Space shows a list instead). **Esc** cancels. The code
shows underlined while you type it. Chinese, Japanese and other input methods
show their draft the same way. The emoji picker above is usually quicker.
Invisible control characters such a code can produce are left out
automatically.

### The right-click menu

At the top is a row of formatting buttons. On a misspelt word, suggestions come
first; in a table, **Table** does. Then: Add side note, Insert emoji, Insert picture or
file, Insert (table, checklist, code block, link, divider, date, time), Cut,
Copy, Paste, Paste as plain text and Select all. On a link it also offers Open
link and Copy link address; in a table, the table's rows, columns and delete;
on a blurred secret, **Not a secret** (see [Secrets](#secrets)).
**Paste** keeps formatting, as Ctrl+V does. **Shift+right-click** shows the
system's own menu instead.

### Suggestions while typing

- **Words and phrases:** a faint suggestion appears, learnt from the notes in
  this workspace. **Tab** or **Right arrow** takes it, **Ctrl+Right** takes
  just its next word, **Esc** dismisses it; Space just types a space. Secrets
  and random-looking strings are never suggested. Turn off in Settings ▸ Notes.
- **Commands:** in code, commands you've typed before are suggested the same way.
  Commands containing passwords or keys are never offered.

### Spell check

On for writing, off for code and technical lines. Misspelt words get a red
underline, in your system's language (en_US if it has none). Right-click one for
suggestions, or to add it to your system's dictionary.


### Writing check
Put the cursor in a paragraph (or select part of one), then **Tools ▸ Check
writing** (or Ctrl+K ▸ Check writing). Threadkit's writer, on this computer,
suggests spelling, grammar and punctuation fixes: taken-out words are struck
through, put-in words underlined. **Use it** applies them (Ctrl+Z undoes),
**Skip** leaves the text as it was. It needs a writer downloaded in Threadkit,
skips code, secrets and Unthreaded notes, and can be turned off in Settings ▸
Notes.
### Share with AI tools
**Settings ▸ Threadkit ▸ Share with AI tools** lets AI apps on this computer,
like Claude Desktop, Claude Code or Cursor, read this workspace's notes. Copy
the lines shown under the switch into the tool's MCP settings. The tool can
list, search and read notes, never change them. Unthreaded notes, the Trash and
secrets stay out, and a workspace with a passcode is never shared. The tool may
send what it reads to its own online service.
### Undo

**Ctrl+Z** / **Ctrl+Y**. Each tab keeps its own undo history. Earlier versions
of a note are also kept: ⋯ ▸ **Version history**.

---

## Code blocks and technical writing

### Code blocks

Make one with **Ctrl+Shift+K**, the **Code block** button, or `/code`. Inside a
block:

- Text stays exactly as typed: spacing, tabs and symbols.
- Buttons at the top right (when you point at it): **Copy** (the whole block),
  **Plain text** (turn it back into normal writing), **Delete** (remove the block;
  **Ctrl+Z** brings it back).
- **Backspace** or **Delete** in an empty block removes it.
- **Ctrl+A** once selects the block; twice selects the whole note.
- **Esc** leaves the block, and **Ctrl+Enter** starts a new page after it; the arrow keys leave it at its edges.
- Optional **line numbers** and **Vim keys** (Settings ▸ Notes).

### Smart Paste

When you paste several lines of commands, code, logs, JSON or config (YAML too), they
become a labelled code block by themselves. One **Ctrl+Z** turns it back into
plain lines (which then stay plain, never marked as code); a second removes the
paste. **Ctrl+Shift+V** always pastes as plain text. Code fenced with ``` (as AI
chats write it) becomes those code blocks, and the writing between them stays
writing. To make a whole paste plain later: select it (**Ctrl+A**) and press
**Ctrl+Space**.

Prose, and bullet or numbered lists of sentences, stay as writing even when a
few lines in them look technical. A line that opens code (ending in `{`, `(`
or `=`) stays with the block it opens.

Pasting **Markdown** (from an AI chat, a README, GitHub) or a formatted **web
page or document** keeps its headings, bold, lists, checklists, links, tables,
callouts and code blocks. One **Ctrl+Z** turns it back into the plain text you copied.

A **text diagram** (boxes and arrows drawn with characters such as `┌─┐ │ ▼`)
goes in whole as one code block, in a fixed-width font with every space kept,
so it lines up as it did.

Very long pastes work the same way: the first **Ctrl+Z** leaves the plain text,
the second removes it. In a long paste (over 300 lines), code becomes a block only
where it clearly is code.

Word's bulleted and numbered lists paste as real lists. Pasting into a code
block keeps the text exactly, less terminal colour codes.

Terminal colour codes (the `\e[31m` kind) are removed when you paste;
**Ctrl+Shift+V** keeps them.

### Recognition in normal writing

Commands (Linux shell, PowerShell, Windows cmd), errors, JSON, SQL and log lines
written in normal paragraphs are marked so they stand out. The marks are only on
screen; your text is never changed. A short command such as `ls` on its own is
marked once you've used it before or near other technical lines.

---

## Organising notes

### Projects (folders)

- **+** beside *Projects* in the side list adds one. Each note belongs to at
  most one project.
- A project's **⋯** (or right-click it): **New note in this project**,
  **Tasks here**, **Rename**, **Delete project**. Deleting asks which you want: move the
  project and its notes to the **Trash** together (like a folder to a recycle
  bin: Restore in the Trash, or Undo, brings it all back), or delete only the
  project and keep its notes under All notes.
- **Drag** a note (or several picked notes) onto a project to move them there;
  onto **All notes** to take them out of a project. A moved note stays moved:
  editing it, or deleting its old project, doesn't touch it.
- **Bring files in where they belong:** drop files from File Explorer onto a
  project, or click a project and press **Ctrl+V** after copying files in File
  Explorer. Text, Markdown, Word, PDF and the like become notes in that project;
  other files (pictures, zips…) go into one new note there, attached. Pasted
  text becomes a new note in the project. Dropped or pasted on the list
  elsewhere, they go into the project you're in.
- **Copy a note out:** ⋯ ▸ **Copy** (or pick notes and press **Ctrl+C** in the
  list) puts it on the clipboard: plain text (Markdown) for any app, formatted
  for Word, email and the like. **Drag** a note out of the list to File
  Explorer, the desktop or another app: it arrives as a .md file (a temporary
  copy, deleted after two minutes). Secrets are
  left out (shown as [REDACTED]) unless *Secrets: kept* is chosen, as with
  Save as.
- Point at a project and click its **+** for a new note in it, in a new tab.
- The top of the side list is one row: the workspace, **Search**, **New note**
  and its **▾** (New tab, New from template, Open, New task, New workspace),
  and the button that hides the list.
- Drag the side list's right edge to make it wider or narrower; double-click
  the edge to put it back. It's remembered.
- The side list reads top to bottom: **Projects**, then the chosen project's
  **Notes**, then its **Tasks**; both headings name the project. They sit one
  under the other and the whole list scrolls as one, with no lines to drag
  between them.
- Click a heading to fold that part away: *Projects* folds down to just the
  project you're in, *Notes* hides the notes, *Tasks* hides the tasks. Click
  again to show it. The app remembers what you folded.
- ⋯ ▸ **Move to project**, or pick several notes (Ctrl/Shift+click) and move
  them together.
- Clicking a project shows only its notes; **All notes** shows everything.
- Threadkit, search and command suggestions can stay inside one project.
- Threadkit ▸ **Projects** suggests projects from notes that share the same hosts,
  services, files or errors.

### Tasks

A checklist is a checklist; a **task** is something you track. A checklist
line becomes a task only when you choose, and you can also make tasks that
belong to no note. Tasks stay in the workspace they were made in.

- **Making one:** in a note, point at a checklist line and click its **⋯** ▸
  **Track as a task** (or *Track, with a due date…* / *with a reminder…*), or
  right-click a line ▸ **Make this line a task**. Pressing Enter after a task
  gives an ordinary checklist line. Lines indented under a task (Tab) are its
  **steps**. In the Tasks view, type in **New task**; a task made while you
  look at one note's tasks becomes a tracked line at the end of that note.
  Anywhere: **Ctrl+K ▸ New task**. **⋯ ▸ Stop tracking** turns a task back
  into a plain line.
- **In a note, tasks stay quiet:** a tracked line shows only its due date
  (grey; blue today; red when late) and, when you point at it, its **⋯**,
  which has everything else: due date, reminder, priority, status, steps,
  subtasks (**Show subtasks here** opens them under the line), and delete.
- The **Tasks** pane at the bottom of the side list (under the notes) has one
  row of icon tabs: **All**, **Due** (today or overdue; its count is red when
  something is), **Upcoming** (the next 7 days), **Inbox** (tasks in no note
  yet) and **Done**, each with a small count. Point at a tab for its name;
  the line under the tabs says which you chose. The tab and the project
  you clicked work together as one filter: *job agent* + **Due** shows only
  job agent's tasks that are due. The list under them shows those tasks while
  your note stays open: tick one there, or click it to open it. Tasks from
  the note you have open are marked with a line at their left; the others
  stay in the list. **Open … in
  full ↗** (or double-click the tab) opens the big Tasks screen. The app remembers the
  view you chose. **+** adds a task. Click *Tasks* to fold the pane. Right-click a project or a note ▸
  **Tasks here** shows that one's tasks.
- **Every task has + and ⋯** (point at it, in the list or the side list):
  **+** adds a subtask; **⋯** has Open, Add a subtask, Add a step, Due date,
  Remind me, Priority, Status, Show in note or Attach to a note, Project and
  Delete. No shortcut needed for any of it.
- **Right-click in a note:** **Make this line a task**; on a task line, **Add
  a subtask…** and **Add a step…**.
- **Done:** a task you tick stays in the side list for the rest of the day,
  struck through. **Done** lists every ticked task; **Delete all done…** moves
  them to the Trash.
- **Deleting a task** moves it to the **Trash** (a note's task leaves its note;
  its subtasks go with it). In the Trash, **Tasks** has two parts, *Completed
  tasks* and *Other deleted tasks*: **Restore** puts a task back (into its note,
  with its steps; its subtasks with it), **Delete** removes it for good
  (it asks, then you hold the button, or Enter, for a second).
- **Steps fold** behind a small "▸ 2" after the line (they open while your
  cursor is in them), and sit a little smaller than your writing.
  Right-click in a note ▸ **Tasks** opens the task you clicked, or this note's
  tasks as a list, board or calendar.
- **One scope everywhere:** choosing a project in Projects (or All notes) also
  scopes the task counts, the tasks in the pane and the Tasks view.
- **The Inbox** holds tasks you made outside a note. **Attach to a note…** in
  a task's view puts it into a note (or a new one) as a checklist line,
  keeping its due date, priority, status, reminder, steps, subtasks and history.
- **Dates:** the due date and **Remind me** open a small calendar: click a day,
  or *Today*, *Tomorrow*, *Next week*; reminders also have *In an hour*,
  *Later today* and a time. In a note: the line's **⋯** ▸ **Due date…** or
  **Remind me…**.
- **Filters** at the top of the Tasks view work for List, Board and Calendar:
  **+ Filter ▾** adds a condition (due, project, note, priority, status), and
  they combine, e.g. *High priority · Project “Lab” · Due within a week*. Each
  shows as a chip with **×**; **Search tasks** finds words in tasks, their
  notes and steps; **Clear** shows everything again.
- The tasks open in the main area as a **List**. **Done** shows ticked tasks
  too. **Esc** closes the view. A **Board** (To do, Doing, Blocked, Done: drag
  a card to change its status) and a **Calendar** (drag a task onto a day to
  set its due date) are kept for those who want them: Ctrl+K ▸ *Tasks: board*
  or *Tasks: calendar*.
- **Click a task** to see it in full: status, priority, due date, project,
  steps and history, with **‹ Previous / Next ›** (Alt+Up/Down). A note's task
  shows its note beside it, ready to edit. Drag the line between the tasks
  and the note to give either more room (double-click it to put it back);
  it's remembered.
- **Ticking either place ticks both:** tick a task in the list and its line is
  ticked in the note; tick the line in the note and the list follows. Done on
  the board ticks it; moving it out of Done unticks it.
- **Steps and subtasks are different.** Steps are quick ticks inside a task
  (in a note: the checklist lines indented under it). A **subtask** is a task
  of its own, with its own status, priority, due date, reminder and history:
  open a task and type in **New subtask**. Subtasks sit indented under their
  task in the list (in a note: the line's ⋯ ▸ **Show subtasks here**). A
  subtask can't have subtasks (give it steps). By default subtasks live in
  Tasks only; Settings ▸ Tasks and reminders can also write a note's subtasks
  into the note, just under the task.
- **Reminders:** in a task's view, **Remind me** sets a day and time. When it comes you get a pop-up and a banner in the
  app; once a day you also get one listing what's due today or overdue. Click
  the pop-up or **Show** to open the task. In a workspace with a passcode the
  pop-ups say how many tasks, never their names.
- **Reminders with the window closed:** by default, closing the window keeps
  Ariadne Threadkit running in the tray (its icon has **Show** and **Quit**), so
  reminders still come. Settings ▸ Tasks and reminders changes this: pop-ups
  only while the app is open, only inside the app, or off; and **Start when I
  log in** (off unless you turn it on) brings it back after a restart.
  **Send a test reminder** shows a pop-up at once, or says why your desktop
  couldn't show one.
- **Reminders from other workspaces:** Settings ▸ Tasks and reminders ▸
  **Reminders from**: *All my workspaces* (the default) or *Only the workspace
  that's open*. Each workspace keeps a small reminder list beside its notes
  (times and dates, updated while it's open), so its reminders come while
  another is open. An encrypted workspace's list holds no task names, so while
  it isn't the open one its pop-ups say only how many are due.
  **Include locked workspaces** (off by default) adds those
  too ("Work (locked): 2 tasks are due"); unlock it to see which.
- A note's task keeps its due date and history when you reword or move the
  line. Delete the line and the task goes (Undo brings it back with its date).
  A finalised note's tasks can't be ticked.
- Zips and backups carry the due dates, priority and status, and the tasks you
  made in the list.

### The note menu (⋯)

On the open note (top right) and on every note in the list (or right-click):

| Item | What it does |
| --- | --- |
| Open in new tab | Opens the note beside the others |
| Rename | Its name (blank uses the first line) |
| Pin to top / Unpin | Keeps it at the top of the list |
| Unthread / Rethread | Ask and Linked notes skip the note, and Threadkit's models never see it. Search still finds it |
| Copy | Puts the note on the clipboard to paste into another app (secrets left out, as with Save as) |
| Duplicate | A copy |
| Tasks here | This note's tasks in the Tasks view |
| Outline | Its headings, to jump between them (**Ctrl+Shift+O**) |
| Page view | Its pages as sheets of paper (see [Page view](#page-view)) |
| Show / Hide line numbers | A number beside every line of this note, whatever Settings says (see [Line numbers](#line-numbers)) |
| Version history… | Earlier versions, to look at or restore |
| Move to project | Choose its project |
| Save as… | Make a file of it (see [Saving](#saving-printing-export-and-import)) |
| Page and document settings… | Paper, margins, title block, header, page numbers, contents |
| Save as template… | Keep it as your own template |
| Export and import… | Zip it with its files, or bring files in |
| Delete | Moves it to the Trash |

### Line numbers

Settings ▸ Notes ▸ **Line numbers on every line** shows a quiet number beside
each line of your notes; a note's ⋯ menu can show or hide them for that note
alone. They're counted as Threadkit counts lines, so "line 42" in a brief or an
answer is the 42 beside the note: a paragraph is one line however it wraps, each
line of a code block is one, and a table row's cells show as a run (*8–10*).
**Line numbers in code blocks** is a separate setting for code blocks' own numbers.

### Sorting

The **Recent ▾** button beside the *Notes* heading sorts by recently opened, name, or date
created. The list shows your 12 newest notes (plus pinned ones); **Show all notes (N more)**
under it lists the rest, and **Show fewer** goes back. **Ctrl+O** and search find any note too.

### Trash

Deleted notes go to **Trash** (bottom of the list): restore them, delete them
forever, or empty the Trash. You can have it empty itself after 7, 30 or 90 days
(Settings ▸ Notes); by default it never does. Deleting forever also removes the
note's versions, search entries and attached files that nothing else uses.

### Several notes at once

Ctrl+click or Shift+click to pick several, then **Delete**, or move them to a
project. One **Undo** brings deleted notes back.

---

## Templates and snippets

### Templates

An empty note offers **Report**, **Meeting**, **Incident** and **All
templates…** under its first line; they go once you type. There's also
**New from template** (the **▾** beside New note) or Insert ▸ **Template** (into the open note).
Four short examples come with the app, plus Blank:

| Group | Templates |
| --- | --- |
| Everyday | Blank, Report, Meeting notes |
| Code & engineering | Incident report |
| Security testing | Penetration test report |

Any note can be a template: ⋯ ▸ **Save as template…**, or ⋯ ▸ **Duplicate** for a one-off copy.

- **Your own:** ⋯ ▸ **Save as template…** on any note. Yours are listed first.
- **Groups:** each template's ⋯ menu moves it to another group or a new group
  you name. Settings ▸ Notes ▸ **Templates and groups…** manages them.
- Type in the search box to find a template by name.
- A template with page breaks opens in [Page view](#page-view).

### Snippets

Text you put in often (a sign-off, a command, a header). Make them in Settings ▸
Notes ▸ **Snippets…**; insert them from Insert ▸ **Your snippets**, the **/**
menu, or **Ctrl+K**.

---

## Finding things

| What | How |
| --- | --- |
| **In this note** | **Ctrl+F**, **F3** for the next match. Options: match case (Aa), whole words (ab), regular expression (.*) |
| **Replace** | **Ctrl+H**. **Enter** replaces this match and moves on; **Ctrl+Enter** replaces all (one **Ctrl+Z** undoes it) |
| **All notes** | **Ctrl+Shift+F**. Best matches first, notes named for the words before ones that only mention them. A result opens the note **at the matching line**. Words match from their start (`conn` finds *connection*), and common spellings count as one (*connection refused* finds `ECONNREFUSED`). A word in no note is widened, and the search says so: a part of a longer word (`refused` finds `ECONNREFUSED`) or a close spelling (`monitorng` finds *monitoring*). If no note has every word, notes with most of them are shown, each saying which words it lacks. Side notes are searched too |
| **Open a note by name** | **Ctrl+O** |
| **Any action** | **Ctrl+K** |
| **Headings in this note** | **Ctrl+Shift+O** (Outline) |

---

## Threadkit

Click **Threadkit** (top right, the same icon Memory had) or press **Ctrl+R**.
It reads your notes and shows what matters, on your own computer. Nothing
leaves your PC. Each tab says at its top what it shows.

**Sizes.** The first time the app starts it asks which size you want. You can
change it any time in **Settings ▸ Threadkit**. Point at a size to see what it
adds.

| Size | Model | Download | What it adds |
| --- | --- | --- | --- |
| **Words only** | None | None | Finds notes by the words in them, links notes that share names and words |
| **Meaning** | IBM Granite Embedding 97M | About 90 MB | Also finds notes said in other words, in about 50 languages, and links notes close in meaning |
| **Meaning and order** | Granite, plus the Horizon Labs reranker | About 330 MB | Also puts the most likely answer at the top. Did best in our tests |

**Writers** (Settings ▸ Threadkit, off until you pick one) answer in a short
sentence above the lines they used. A writer only says what the lines say; if it
can't, you get the lines alone. Written answers can still be wrong, so check the
lines under them.

| Writer | Model | Download | What it's like |
| --- | --- | --- | --- |
| **Smaller writer** | Qwen3.5 0.8B | About 810 MB | Light and careful: writes only when your notes make the answer clear, so you often get just the lines |
| **Stronger writer** | Qwen3.5 2B | About 1.3 GB | Answers more of your questions, in fuller sentences. A little slower, and now and then it joins facts that don't belong together, so check the lines |

These tips come from our own tests on made-up notes. They're no guarantee: your
notes may give different results.

Moving to a smaller size asks whether to keep or delete the bigger model. A
deleted model can be downloaded again any time. Downloads come from the app's
GitHub page, or from Hugging Face if GitHub can't be reached, and each file is
checked before it's used.

| Tab | What it shows |
| --- | --- |
| **Ask** (**Ctrl+Shift+Y**) | Ask in plain words: *when is the parents' evening*, *how much was the March electricity bill*, *who is fixing the boiler*, *errors on db01*, *what did I do yesterday*, *to-dos this week*. Case doesn't matter (*mysql* finds *MySQL*). It shows how it read the question (*fixes*, *host db01*, *changed yesterday*) and answers with lines from your notes, grouped by note; click one to open the note at that line. Words it can't place are matched as plain words, and it says so. If nothing matches, it says **Not in your notes** and what it looked for. It understands: amounts, dates, times, people, to-dos, done, decisions, questions, readings (*kWh*, *kg*), contacts; errors, fixes, commands (*ran*), hosts, files, links, services, *didn't work*, ideas, confirmed; *today*, *yesterday*, *this week*, *last week*, *this month*, *last 3 days*, month names (in several languages) and years; *last time* / *latest* (newest note only). Dates written in a line count first, then when the note was last changed |
| **Resume** | Where you left off in this note: your last line, commands you ran, errors, and lines you started with words like *TODO*, *next*, *need to* (next steps), *maybe*, *I think* (ideas), *fixed*, *root cause*, *works now* (fixes), *didn't work*, *no luck* (failed tries), *confirmed* (checked). Click any item to jump to it |
| **Seen before** | This note's errors found in your other notes, with what you did next and what fixed it (notes with a fix come first, then ones that say what didn't work); and **Linked notes**: notes about the same thing, each with why (*Both mention: …* or *Close in meaning*). Opening one teaches Threadkit the link is right; **Not linked** hides a wrong one |
| **Working set** | Across all notes: what you worked on in the last 7 days, errors with no fix written yet in any note from those days, and your latest commands |
| **Projects** | Your projects, and projects suggested from notes that belong together |

The **Project** box at the top of the panel sets this note's project; **Only this
project** keeps Threadkit inside it.

**Fix recall.** When the cursor is on an error line you've met before in
another note, even on another host, port, path or day, a bar above the note
says **Seen before in N notes**, with the last fix written there and what
didn't work. **Open the fix** goes to that line; **Dismiss** keeps that error
quiet for this session.

**Make a brief** (Tools ▸ Make a brief, Ctrl+K ▸ Make a brief, or from Threadkit ▸ Ask). Turns what
Threadkit recorded in a time range, optionally only notes about a host or word, into
a **Handover** (still open, then the timeline), **Stand-up** (done, next,
blockers), **Postmortem** (timeline, fixes and causes, follow-ups, places for
impact) or **Pentest report** (scope from the hosts touched, then the
timeline). You see it first; **Make it a note** opens it as a new note to edit.
Every line says which note and line it came from; secrets are left out.

**Tip:** write the way you would anyway — "tried restarting nginx, didn't work",
"fixed: the pool size was 10" — and Resume and Seen before fill in by themselves.

With **Blur secrets** on (Settings ▸ Secrets), passwords and keys show as
••••• in Threadkit and in search results, as they're blurred in the note.

---

## Security tools

**Tools** in the toolbar works on the selected text (or the whole note when
nothing is selected).

**What you write** (asked once at the first start, changed in Settings ▸ Notes)
sets what Tools shows first: *Security work* shows every tool, *Technical
notes* puts the security tools under **Security tools ▸**, and *Everyday notes*
puts all but Make a brief, Check writing and the time under **More tools ▸**.
**Tools ▸ Pin to toolbar** puts Brief, IOCs, CVSS, Defang, SHA-256 or UTC time
beside Tools, one click away; pick it again to unpin.

| Tool | What it does |
| --- | --- |
| **Extract indicators (IOCs)…** | Finds IPv4 and IPv6 addresses, URLs, domains, email addresses, MD5, SHA-1 and SHA-256 hashes and CVE numbers. Copy them, defanged or not |
| **CVSS 3.1 calculator…** | Pick the metrics and get the base score and severity (FIRST's formula); paste or select a vector string to start from it. Inserts the vector and score |
| **Defang / Refang selection** | `http://evil.com` ↔ `hxxp://evil[.]com` |
| **Transform selection** | Base64, URL and hex encode/decode, decode a JWT, UPPER / lower case, sort lines, remove duplicate lines, remove terminal colour codes |
| **Hash** | SHA-256, SHA-1 or MD5 of the selection, copied |
| **Insert time (UTC)** | A log-style time stamp (**Ctrl+Shift+;**) |
| **Finalise this note** | Makes the note read-only and records the time and a SHA-256 of its content, for your records. A banner shows the hash; if the content is changed outside the app by accident, it says so. To prove it to someone else, keep a copy of the hash somewhere they trust: whoever can edit the notes file could change both. **Unfinalise** makes it editable again |

---

## Secrets

The app recognises passwords, API keys and tokens in notes, for example
`password=…`, `API_KEY=…`, `DB_PASSWORD=…`, `GITHUB_TOKEN: …`,
`client_secret: …`, passwords in `mysql -p…`,
`sshpass -p`, `curl -u user:pass`, `Authorization: Bearer …`, passwords inside
connection strings and Git URLs, AWS access keys, Slack and Stripe tokens, JWTs
and private keys. Also `pw: …` and `PIN=…`, and a password written without
`=` or `:` (`password Fake-pass-42`, `password is Fake-pass-42`) when it looks
like one (has a digit or a symbol), so "password reset" stays as written.

- **Blur on screen** (Settings ▸ Secrets): secrets are blurred; point at one to
  see it. Also in search results, Threadkit, Tasks, Trash, Version history and
  text files opened beside the note.
- **Leave out of saved files** (Settings ▸ Secrets, on by default): Save as,
  a note's zip and printing replace each secret with `[REDACTED]`: in the text,
  link addresses, side notes, the page title, author and header, and the file
  name too. A secret split by formatting (`token=` then a bold value) counts.
- **Per note:** when a note has secrets, a **Secrets: left out / kept** switch
  appears beside Save as. Choosing *kept* shows an extra warning before saving.
- Exports of every note and backups always keep everything, so nothing is lost.
- **Not a secret:** right-click a blurred value ▸ **Not a secret**. It stops
  blurring in that note and is kept when you save or print the note. The note
  remembers only a fingerprint (SHA-256) of the value, never the value.
  Right-click it again ▸ **Mark as secret** to undo.
- Pasting a secret shows a short notice.
- Word suggestions never learn secrets.

---

## Files: read, edit, and open in their programs

A file attached to a note, or one on your computer (▾ beside New note ▸
**Open a file from the computer…**, or Ctrl+K "Open a file"), opens in the side
panel beside the note. Files opened from the computer are listed under
▾ ▸ **Recent files**. The app is also listed in Windows' **Open with** for
text, log, Markdown, JSON and CSV files (on Linux, for the same types): the file
opens beside the note, even if the app was hidden in the tray. Installing the
app never makes it the default program for any type.

| File | Shown as | To edit |
| --- | --- | --- |
| Text, config, code, logs, CSV and any other text file | Text with line numbers | **Edit**, here, exactly |
| JSON | Laid out to read (two spaces per level), or **Source** as written | **Edit**, here, exactly |
| Markdown, web pages | Formatted, or **Source** | **Edit** the source here |
| Word (.docx), OpenDocument (.odt), Rich Text (.rtf) | Formatted, with pictures | **Open in** its program (LibreOffice, Word…), or **Make a note** |
| Excel (.xlsx), OpenDocument sheets (.ods), CSV | Each sheet as a table (formulas show their results) | **Open in** its program; CSV also with **Edit** |
| PDF | Its pages as they look; text can be selected | **Edit a copy** (a new note), or **Open in** a PDF editor; **highlights and comments** here |
| Pictures | The picture | Not edited here |
| Anything else (programs, archives, captures, databases) | What it is, and its first bytes | Not edited here |

**Reading it.** Long lines wrap in text, logs and JSON (code doesn't); the
wrap button at the top of the panel switches it, and the choice is remembered.
Numbers stay beside their lines and aren't copied with the text. **Ctrl+F**
in the panel (or its magnifier) finds words in the file itself, not the note:
Enter or F3 for the next, Shift+Enter for the previous, Esc closes it. It works
in text views (text, logs, JSON, Markdown or web page source, CSV as text); a
PDF has no find yet. **Full
screen** shows the file over the whole window; **Esc** or the same button brings
it back beside the note. While secrets are blurred, a secret in a file's name or
folder is hidden as in note names.

**Editing a text file here.** **Edit** opens it in a tab marked with its type.
The bar above it says which file, its text encoding and line endings. Nothing is
written to the file until **Save to file** (Ctrl+S); the file keeps its encoding,
byte-order mark, line endings and final newline, so only what you changed
changes. **Undo all changes** goes back to what's in the file. Closing the tab
with changes not saved asks first. If another program changed the file since you
opened it, saving asks whether to save over it or load theirs. A file that is a
link to another file says so in the panel: saving changes the file it points
at, and the link stays a link. A file being
edited isn't a note: it doesn't show in the note list, search or Threadkit.

**The original is kept.** The first time a file is saved over (here, or by its
program), the app keeps the version from before. **Restore original** in the
panel puts it back.

**Editing in its program.** Documents, spreadsheets, presentations and PDFs are
edited in their own programs, so nothing about them is lost. **Open in** names
the program it will use; when several can open the file, the list beside it
chooses another (for example LibreOffice Draw to edit a PDF instead of a viewer),
and that choice is remembered for the type. Check the name: a program that sends
files online (a web or AI app) would send yours too. A file on your computer simply opens there. An attached file opens as a
copy; each time you save in that program, the attached file here is updated.
Click **Done** when you've finished: the last save comes back and the copy is
removed. (In a workspace with a passcode, the copy is readable while it's out;
it's also removed when the workspace locks.) Only documents whose contents match
their type are opened this way, so a program disguised as a .pdf never runs.

**PDF highlights and comments.** Select words on a page and choose
**Highlight** or **Comment**, or click **Comment** and then a spot on the page.
Click a mark to add a note, change its colour, or remove it. **Marks (N)** lists
them all. Marks are kept by the app, not written into the PDF.

## Saving, printing, export and import

### Save as (Ctrl+S)

Makes a file of the open note. The Save window lists every type and starts on
the one you used last:

| Type | Notes |
| --- | --- |
| Markdown (.md) | GitHub-style, with tables, callouts and footnotes |
| Plain text (.txt) | |
| PDF (.pdf) | A real PDF with pictures, header and page numbers |
| Word (.docx) | Opens in Word, Google Docs and LibreOffice; side notes become comments |
| Rich text (.rtf) | |
| Web page (.html) | |
| JSON (.json) | The note's exact content |

PDF and Word files saved by the app carry the note inside, so importing them
again brings back the exact note, pictures included.

**PDFs with attached files and a password** (in the Export window, under the
file types):

- **Include attached files** puts every attached file inside the PDF, not only
  the pictures. PDF readers show them in their attachments panel, and importing
  the PDF brings the note back with its files. The choice is kept (also in
  Settings ▸ Notes). Anyone with the PDF can take the files out, and some mail
  filters block PDFs that carry programs.
- **Password** locks the PDF with AES-256: the pages and everything inside open
  only with the password, in any PDF reader. It needs 12 characters or more
  (whoever has the file can keep guessing), typed twice. It's used for that one
  save and not kept. The app can't import a locked PDF back; keep the note, or
  save an unlocked copy too.

### Print (Ctrl+P)

With the title block and contents list if set in Page and document settings.

### Page and document settings

⋯ ▸ **Page and document settings…**: A4 or Letter, portrait or landscape,
margins; title, author and date at the top; a header line; "Page X of Y"; a
contents list from the headings.

### Export and import (Ctrl+Shift+S, or the arrow beside Save as)

- **Save this note as** any of the types above.
- **As a zip, with attached files:** this note, or all notes. Every file is
  read back and checked before the zip is kept.
- **Bring notes back in:**
  - **Import files:** Word (.docx), OpenDocument (.odt), PDF, Rich text (.rtf),
    web pages, text, Markdown (lists, checklists, tables and callouts as
    themselves), code and config. You can also drop files onto the
    note list, or onto a project to file them there. Web pages keep only what a note can hold; nothing on the page
    runs. Scanned PDFs are read if tesseract and pdftoppm are installed. One import can
    take up to 1,000 files and 500 MB together (100 MB per file); for more, import
    in groups.
  - **Import a zip:** brings an exported zip back with its files and projects.
    Nothing is replaced, and notes you already have are skipped.

---

## Workspaces and the passcode lock

### Workspaces

Separate sets of notes, for example *Work*, *Personal* or *Client A*. Each has
its own notes, files, projects, templates, snippets, search, memory, backups
and sign-ins. Nothing in one workspace can see another.

- The **Workspace** switcher is at the top of the note list. Click it to switch.
- **New workspace…** (in the switcher's menu, or **New workspace** in the list):
  give it a name, and it opens.
- **Manage workspaces…**: rename, delete (you type its name to confirm; one
  with a passcode also needs its passcode or recovery key), and the passcode
  lock.

### Encrypt this workspace
When a workspace isn't encrypted yet, Ariadne offers **Encrypt this
workspace** when it starts. You get a recovery key to write down, then type its
last 5 characters back; only then is anything encrypted. Afterwards the
workspace opens by itself on this computer, as before. On a new computer, or
after Windows is reset, it asks for the recovery key once. **Later** asks again
next time Ariadne starts.

Lost the recovery key? While the workspace still opens here, choose Manage
workspaces… ▸ **New recovery key…**. The old one stops working. Backups you make
are locked only if you set a backup password (see Backups).

### Passcode lock

Lock a workspace so its notes can only be opened with a passcode.

1. Switcher ▸ **Lock with a passcode…** (or Manage workspaces…).
2. Choose the kind of passcode:
   - **Password** (chosen for you, the stronger one): 8 or more, best as a few
     words. You press Enter to open it.
   - **PIN**: 4 to 6 characters, for this computer only. The workspace opens by
     itself at the last one.

   Type it twice, and choose when the workspace locks again by itself: when the
   app closes, or after 5, 10, 30 or 60 minutes without use.
3. **Write down the recovery key** it shows (once). It opens the workspace if you
   forget the passcode.

Then:

- Everything in that workspace is encrypted on disk: the notes database and every
  attached file. The app itself can't read them without the passcode or recovery key.
- **Opening it:** type the passcode. A PIN opens at the last character; a
  password opens when you press Enter. Enter always works for both. (Locked
  before this version? Press Enter once; after that it opens by itself.)
  Forgotten it? Choose **Use the recovery key**.
- A PIN works only on the computer it was set on: part of its key stays in that
  computer's keyring, so copied files can't be opened by guessing the PIN. On
  another computer, or after Windows is set up again, use the **recovery key**,
  then set a new PIN. Someone signed in to your computer account can reach that
  part, so for very private notes choose **Password**. A PIN set before 0.21 is
  tied to the computer the next time you open the workspace with it.
- **Lock now** from the switcher's menu; a padlock shows on the switcher.
- A file opened in its own program (Word, for example) comes back before the
  workspace locks. If that program still has it open and the computer won't
  let the copy go (Windows does this), the app says which file to close first.
- A wrong passcode says **Wrong PIN** (or password) and empties the box, ready for
  the next try. Each try after a wrong one waits a little longer (not shown).
- Closing the window may only hide the app in the tray, which doesn't count as
  closing. To lock at once, use **Lock now**, or **Quit** from its tray icon.
- Change or remove the passcode from Manage workspaces…. **New recovery key…**
  there makes a new recovery key without changing the passcode: it asks for the
  passcode (or the current key), shows the new key once, and the old one stops
  working.

**If both the passcode and the recovery key are lost, the notes cannot be
recovered.** Keep the recovery key somewhere safe, away from the computer.

---

## Backups

**Backups** (bottom of the note list):

- **Folder:** where backups go — another drive, a USB stick, or a folder that
  Google Drive, OneDrive or Dropbox syncs (which puts them in the cloud too).
- **Back up:** off (only when you press **Back up now**), every day, every week,
  or when you close the app (quit it, if closing the window keeps it in the
  tray); **keep the newest** N of this workspace's backups. Each backup's name
  ends with a code for its workspace, so workspaces (and computers) can share a
  folder or a cloud account without clearing out each other's.
- Backups made before 0.23.2 don't say which workspace they are from, so the app
  never clears them out: delete them yourself once you don't need them.
- **Password:** lock backups with a password (AES-256; 7-Zip and most zip tools
  open them with it). If it's lost, nobody can open them.
- **Restore…**: brings notes back from a backup zip; nothing is
  replaced.
- Each backup is a checked zip of all notes and attached files in this workspace.
  Its file name has the workspace's name, unless the backup is locked.

The app can also send each backup to Google Drive or Dropbox: sign in under
*Also send each zip to*. For OneDrive, use a folder it keeps in sync.

---

## Settings

**Ctrl+,** or **Settings** (bottom of the note list, or the gear at top right).
The parts are listed on the left; click one to jump to it.

| Part | Settings |
| --- | --- |
| Appearance | Theme (same as the computer, light, dark); text size; note font and code font (Source Serif 4 for notes and JetBrains Mono for code at first; also Inter, IBM Plex Sans/Mono, Fira Code, Cascadia Code, Source Code Pro, or your system's), code text size (Small, Medium, Large; it follows the note's text size), with a preview |
| Notes | What you write (which tools Tools shows first); list order; when the Trash empties itself; word suggestions; Vim keys and line numbers in code blocks; line numbers on every line; attached files inside saved PDFs; Snippets…; Templates and groups… |
| Secrets | Blur on screen; leave out of saved files and printing |
| Workspaces | Opens Workspaces |
| Backups | Status of the last backup; opens Backups |
| Cloud accounts | Google Drive and Dropbox, for importing and for backups |
| AI and network | Says what AI runs (only Threadkit's models, on this computer, if you downloaded them); lists every connection the app made since it started (cloud accounts, and the daily check for a new version, which you can turn off or run with **Check now**) |
| Help | Keyboard shortcuts; About (version, licence, privacy policy, open-source licences) |

---

## Keyboard shortcuts

| Keys | Action |
| --- | --- |
| Ctrl+K or Ctrl+Shift+P | Commands: every action by name (on selected text, Ctrl+K makes a link) |
| Ctrl+, | Settings |
| Ctrl+/ | This list, in the app |
| Ctrl+N | New note |
| Ctrl+T / Ctrl+W | New tab / close tab |
| Ctrl+Shift+T | Reopen the last closed tab |
| Ctrl+Tab / Ctrl+Shift+Tab, Ctrl+PageDown / Ctrl+PageUp | Next / previous tab |
| Ctrl+1 … Ctrl+8, Ctrl+9 | Go to that tab, the last tab |
| Ctrl+O | Open a note |
| Ctrl+Shift+F | Search all notes |
| Ctrl+F, F3 | Find in this note, find next |
| Ctrl+H | Find and replace (Ctrl+Enter replaces all) |
| Ctrl+S | Save as a file (in a tab editing a file: Save to file) |
| Ctrl+Shift+S | Export and import |
| Ctrl+P | Print |
| F2 | Rename |
| Ctrl+\\, F6 | Split view, move between notes (Shift+F6 back) |
| Ctrl+A | Select the part you're in (a note, an open file, a panel); again for more |
| Ctrl+R | Threadkit |
| Ctrl+Shift+Y | Ask Threadkit |
| Ctrl+Shift+O | Outline |
| Ctrl+Shift+B | Show or hide the note list |
| / at the start of a line | Insert menu |
| Ctrl+Shift+K | Code block; on a code block, back to plain text |
| Ctrl+Shift+A | Attach files |
| Tab / Shift+Tab | In a bulleted, numbered or check list: move the line in or out (a list's first line goes under the list above it; a checklist line under a task becomes its step). In a table: next or previous cell. Elsewhere Tab types a tab |
| Ctrl+End / Ctrl+Home | Jump to the note's end / top (Cmd+↓ / Cmd+↑ on a Mac); in a code block, the block's own end / top (Esc leaves it) |
| Ctrl+Space | Back to normal text: styles, code blocks and code lines become plain |
| Ctrl+Shift+M | Side note on the selected text |
| Ctrl+Shift+V | Paste as plain text |
| Ctrl+Shift+; | Insert the time (UTC) |
| Ctrl+B, Ctrl+I, Ctrl+U | Bold, italic, underline |
| Ctrl+Shift+X, Ctrl+E | Strikethrough, inline code |
| Ctrl+Alt+1 / 2 / 3, Ctrl+Alt+0 | Headings, normal text |
| Ctrl+Shift+8 / 7 / 9 | Bullet list, numbered list, checklist |
| Ctrl+Enter | Start a new page (also from a code block); in a checklist, tick or untick the item |
| Alt+↑ / Alt+↓ | Move the line, block or list item up or down; in a table, the row |
| Alt+← / Alt+→, Alt+Shift+← / → | In a table: move the column; make it narrower or wider |
| Click a link | Show its full address, with Open and Copy (also in any opened file: an address written in a text file, a spreadsheet or a PDF is a link too) |
| Ctrl+click a link | Open it |
| ``` then Enter | Code block (```bash gives it a language) |
| Ctrl+Z, Ctrl+Y or Ctrl+Shift+Z | Undo, redo |
| Ctrl+= / Ctrl+- / Ctrl+0 | Bigger, smaller, usual text in the note you're in (Page view too) |
| F11 | Focus mode |
| Tab or Right arrow / Ctrl+Right / Esc | Take a suggestion / take its next word / dismiss it |

---

## Questions

**Where are my notes stored?**
In `~/.ariadne-threadkit` on Linux. Extra workspaces are in its `workspaces`
folder. Use **Backups** rather than copying these folders by hand. On Windows
it's the `.ariadne-threadkit` folder in your user folder.

**What happens to my notes if I uninstall the app?**
On Windows the uninstaller asks: **Keep my notes** (already chosen; installing
the app again brings them back) or **Remove everything** (can't be undone).
Updating never removes them. On Linux, removing the package always keeps your
notes in `~/.ariadne-threadkit`; delete that folder yourself if you don't want
them. Either way, backups you saved in other folders stay, and so do cloud
sign-ins and the backup password in the system's password store (Credential
Manager on Windows): sign out in the app first to remove a sign-in.

**Does the app use the internet?**
Only a little, and never with your notes. Once a day it asks GitHub whether a
new version is out (Settings, AI and network, turns it off). When one is, a
notice says so and **Download** opens its page in your browser; the app never
installs anything by itself. It also opens a link in your browser when you
click Open, and (when set up) talks to Google, Microsoft or Dropbox when you
sign in to them.

**Is it AI?**
Only if you choose a Threadkit size with a download. Those are small models that run on your computer and never see secrets or notes marked Unthread. Without a download, everything is rules on your computer.

**I deleted a note by mistake.**
Click **Undo delete** at the bottom of the window, or open **Trash** and restore it.

**A paste became a code block but I wanted plain text.**
Press **Ctrl+Z** once, or use the block's **Plain text** button. Use
**Ctrl+Shift+V** to paste as plain text from the start.

**Can someone else open my notes?**
Anyone using your computer account can, unless the workspace has a passcode.
A locked workspace is encrypted and needs the passcode or recovery key.

**What's the difference between “Save as” and “Export and import”?**
**Save as** makes one file of one note (PDF, Word…). **Export and import** makes a zip of a
note or all notes with their attached files, or brings files and zips back in.

**Something's broken. How do I tell you?**
Settings ▸ Help ▸ **Report a problem** (or Ctrl+K). It shows the app's and your
system's version and the last few error messages, never your notes. Change or
remove anything, then **Copy and open form**, paste, and submit. The app
itself sends nothing.

See also: [Privacy]({{ '/privacy/' | relative_url }}).

  </article>
</div>

<script>
(function () {
  // Wrap Markdown tables in scrollable boxes so 320 px phones never scroll sideways
  document.querySelectorAll('.page-prose table').forEach((t) => {
    const w = document.createElement('div');
    w.className = 'table-scroll';
    t.parentNode.insertBefore(w, t);
    w.appendChild(t);
  });

  // Add subtle anchor links to every h2 and h3 heading
  document.querySelectorAll('.guide-body h2[id], .guide-body h3[id]').forEach((h) => {
    const a = document.createElement('a');
    a.className = 'heading-anchor';
    a.href = '#' + h.id;
    a.setAttribute('aria-label', 'Link to ' + h.textContent.trim());
    a.textContent = '#';
    h.appendChild(a);
  });

  function wireSearch(inputId, listId, emptyId, emptyTextId, clearId, closeDetails) {
    const input = document.getElementById(inputId);
    const list = document.getElementById(listId);
    const empty = document.getElementById(emptyId);
    const emptyText = document.getElementById(emptyTextId);
    const clearBtn = document.getElementById(clearId);
    if (!input || !list) return;
    const items = Array.from(list.querySelectorAll('li'));
    function filter() {
      const q = input.value.trim().toLowerCase();
      let shown = 0;
      items.forEach((li) => {
        const match = !q || li.textContent.toLowerCase().includes(q);
        li.hidden = !match;
        if (match) shown++;
      });
      if (q && shown === 0) {
        emptyText.textContent = 'No heading matches “' + input.value.trim() + '”.';
        empty.hidden = false;
        items.forEach((li) => { li.hidden = false; });
      } else {
        empty.hidden = true;
      }
    }
    input.addEventListener('input', filter);
    clearBtn.addEventListener('click', () => { input.value = ''; filter(); input.focus(); });
    if (closeDetails) {
      list.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => { closeDetails.open = false; }));
    }
  }

  wireSearch('guide-q', 'guide-toc', 'guide-empty', 'guide-empty-text', 'guide-clear', null);
  wireSearch('guide-q-mobile', 'guide-toc-mobile', 'guide-empty-mobile', 'guide-empty-text-mobile', 'guide-clear-mobile', document.getElementById('guide-mobile-toc'));

  // Active section marker along desktop contents rail
  const tocLinks = Array.from(document.querySelectorAll('#guide-toc a'));
  const targets = tocLinks.map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  if ('IntersectionObserver' in window && targets.length) {
    const io = new IntersectionObserver((entries) => {
      const vis = entries.filter((e) => e.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
      if (!vis.length) return;
      const id = '#' + vis[0].target.id;
      tocLinks.forEach((a) => a.classList.toggle('active', a.getAttribute('href') === id));
    }, { rootMargin: '-12% 0px -70% 0px' });
    targets.forEach((t) => io.observe(t));
  }
})();
</script>