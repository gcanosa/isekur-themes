<div align="center">

# iSekur themes

**Community color themes for [iSekur](https://github.com/gcanosa/iSekur), the terminal IRC client with a built-in webchat.**<br>
One small text file colors both the terminal and the webchat.

[![check](https://github.com/gcanosa/isekur-themes/actions/workflows/check.yml/badge.svg)](https://github.com/gcanosa/isekur-themes/actions/workflows/check.yml)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)
[![Pull requests welcome](https://img.shields.io/badge/pull%20requests-welcome-brightgreen.svg)](#publish-your-theme)

[**Website**](https://gcanosa.github.io/isekur-site/) · [**Manual**](https://gcanosa.github.io/isekur-site/docs.html#themes) · [**iSekur**](https://github.com/gcanosa/iSekur) · [**Plugins**](https://github.com/gcanosa/isekur-plugins)

<table>
  <tr>
    <td><img src="https://gcanosa.github.io/isekur-site/img/chat-neon.png" alt="iSekur in the Neon theme" width="400"></td>
    <td><img src="https://gcanosa.github.io/isekur-site/img/chat-dracula.png" alt="iSekur in the Dracula theme" width="400"></td>
  </tr>
  <tr>
    <td align="center"><sub>Neon</sub></td>
    <td align="center"><sub>Dracula</sub></td>
  </tr>
  <tr>
    <td><img src="https://gcanosa.github.io/isekur-site/img/chat-rose-pine.png" alt="iSekur in the Rosé Pine theme" width="400"></td>
    <td><img src="https://gcanosa.github.io/isekur-site/img/chat-mirc.png" alt="iSekur in the mIRC theme" width="400"></td>
  </tr>
  <tr>
    <td align="center"><sub>Rosé Pine</sub></td>
    <td align="center"><sub>mIRC</sub></td>
  </tr>
</table>

</div>

The 48 themes that come with iSekur are installed with it: try them with `/theme`. This repo holds the themes
people add after that, the rules for making your own, and the [screenshots](screenshots) iSekur's webchat shows
in `/theme` (for those 46 too).

**Contents:** [Themes](#themes-in-this-repo) · [Install](#install-a-theme) · [Fonts](#fonts) · [Make one](#make-a-theme) ·
[Publish yours](#publish-your-theme) · [The format](#the-format) · [Questions](#questions)

---

## Themes in this repo

Generated from [index.json](index.json), which lists every theme here with its author, description, date and sha256.

<!-- themes:start -->
| Theme | Author | What it looks like | Install |
|---|---|---|---|
| **amoled** | Gerardo Canosa | The Lounge's AMOLED theme (by realies) with its layout: true black with blue accents, tabs down the left, rounded window<br><a href="screenshots/amoled.png"><img src="screenshots/amoled.png" alt="amoled" width="240"></a> | [.theme](themes/amoled.theme) |
| **bitchx** | Gerardo Canosa | Old BitchX look: blue &lt;nick> brackets, blue status bar, no panels, the Px437 IBM VGA font. Needs iSekur 0.6.2 or newer<br><a href="screenshots/bitchx.png"><img src="screenshots/bitchx.png" alt="bitchx" width="240"></a> | [.theme](themes/bitchx.theme) |
| **epic** | Gerardo Canosa | Stock EPIC5: black and white, bright reverse status bar, > prompt, *** lines. Needs iSekur 0.6.2<br><a href="screenshots/epic.png"><img src="screenshots/epic.png" alt="epic" width="240"></a> | [.theme](themes/epic.theme) |
| **example-ocean** | Gerardo Canosa | A dark navy theme with cyan and mint accents; the model that docs/template.theme explains line by line<br><a href="screenshots/example-ocean.png"><img src="screenshots/example-ocean.png" alt="example-ocean" width="240"></a> | [.theme](themes/example-ocean.theme) |
| **ircii** | Gerardo Canosa | Stock ircII: black and white, grey reverse-video status bar, *** lines, no timestamps. Needs iSekur 0.6.2<br><a href="screenshots/ircii.png"><img src="screenshots/ircii.png" alt="ircii" width="240"></a> | [.theme](themes/ircii.theme) |
| **irssi** | Gerardo Canosa | irssi's stock look: grey &lt;nick> brackets, blue -!- lines, blue topic and status bars, no side panels<br><a href="screenshots/irssi.png"><img src="screenshots/irssi.png" alt="irssi" width="240"></a> | [.theme](themes/irssi.theme) |
| **lounge** | Gerardo Canosa | The Lounge's light Default theme and layout: slate sidebar, white chat, sans-serif font (colors from The Lounge, MIT)<br><a href="screenshots/lounge.png"><img src="screenshots/lounge.png" alt="lounge" width="240"></a> | [.theme](themes/lounge.theme) |
| **lounge-morning** | Gerardo Canosa | The Lounge's dark Morning theme and layout: slate sidebar, dark blue chat, sans-serif font (colors from The Lounge, MIT)<br><a href="screenshots/lounge-morning.png"><img src="screenshots/lounge-morning.png" alt="lounge-morning" width="240"></a> | [.theme](themes/lounge-morning.theme) |
| **matrix** | Gerardo Canosa | Green phosphor on black, like falling code, with &lt;nick> brackets and the VT323 font<br><a href="screenshots/matrix.png"><img src="screenshots/matrix.png" alt="matrix" width="240"></a> | [.theme](themes/matrix.theme) |
| **matrix-light** | Gerardo Canosa | The Matrix by day: deep green on pale green-white, with &lt;nick> brackets and the VT323 font<br><a href="screenshots/matrix-light.png"><img src="screenshots/matrix-light.png" alt="matrix-light" width="240"></a> | [.theme](themes/matrix-light.theme) |
| **mc** | Koragg Knightwolf | A MidnightCommander/mc inspired theme.<br><a href="screenshots/mc.png"><img src="screenshots/mc.png" alt="mc" width="240"></a> | [.theme](themes/mc.theme) |
| **weechat** | Gerardo Canosa | WeeChat's stock look: grey bars, buffer list left, nick list right, [nick] prompt. Needs iSekur 0.6.2<br><a href="screenshots/weechat.png"><img src="screenshots/weechat.png" alt="weechat" width="240"></a> | [.theme](themes/weechat.theme) |
| **zenburn** | Gerardo Canosa | The Lounge's Zenburn theme (by JP Smith) with its layout: low-contrast browns and greens, tabs down the left, rounded window<br><a href="screenshots/zenburn.png"><img src="screenshots/zenburn.png" alt="zenburn" width="240"></a> | [.theme](themes/zenburn.theme) |
<!-- themes:end -->

## Install a theme

### From iSekur

Run `/theme` in the terminal or the webchat (iSekur 0.6.1 or newer). The themes
here are listed under **Available**: move over one to see it, and press **Enter** to install it and switch to it.
A **◆** marks a theme that didn't come with iSekur; **Alt+U** (or **Delete**) uninstalls it.

> [!NOTE]
> A theme file you already have under the same name is never overwritten: rename or remove yours first.

### By hand

```sh
mkdir -p ~/.config/isekur/themes
curl -L -o ~/.config/isekur/themes/example-ocean.theme \
  https://raw.githubusercontent.com/gcanosa/isekur-themes/main/themes/example-ocean.theme
```

Then run `/theme example-ocean` in iSekur. It shows at once: **Enter** keeps it, **Esc** goes back, and `/save`
keeps it after a restart. The webchat uses the same theme.

### Fonts

In the webchat, some themes are made for a font your computer may not have. Without it they work the same, in a plain
monospace font, and the webchat tells you which one to get:

| Theme | Font | Where to get it |
|---|---|---|
| **matrix**, **matrix-light** | VT323 | [Google Fonts](https://fonts.google.com/specimen/VT323) (free, Open Font License) |
| **bitchx** | Px437 IBM VGA 8x16 | [The Oldschool PC Font Resource](https://int10h.org/oldschool-pc-fonts/) (free, CC BY-SA): take that font out of the pack |
| **mirc**, **mirc-dark** (they come with iSekur) | Fixedsys Excelsior | [FSEX302.ttf](https://github.com/kika/fixedsys/releases) |

Install the font on the computer the browser runs on, then quit the browser completely and open it again. The other
themes here use fonts your system already has. The terminal always uses its own font: set it in your terminal's settings.

## Make a theme

1. Copy [docs/template.theme](docs/template.theme) to `themes/<your-name>.theme`. It lists every key with what it
   colors; keep only the ones you want to change, or change them all.
2. Install your copy (see [By hand](#by-hand)) and try it with `/theme <your-name>`. Look at the terminal **and**
   the webchat, in a busy channel, with the nick list on, a highlight, a join and a notice.
3. Run the checks, which read your file the way iSekur does and name each problem with its line number:

   ```sh
   python3 check.py
   ```

> [!TIP]
> The [format](#the-format) section below has every rule, with examples of what is and isn't valid.

## Publish your theme

Send it as a pull request; you can do it all from the GitHub website, no tools needed. The steps below start from
nothing.

### At a glance

| What | Where | |
|---|---|---|
| Your theme | `themes/<your-name>.theme` | required |
| Its details | an entry in [`index.json`](index.json) | required |
| A picture of iSekur in it | `screenshots/<your-name>.png` | made for you after the merge |

**The name:** lowercase letters, digits and dashes, 2 to 40 characters, and not one iSekur ships
(`dracula`, `nocolor`...).

**The `index.json` entry**, which iSekur's `/theme` picker shows:

```json
{
  "name": "your-name",
  "author": "Your Name",
  "github": "your-github-user",
  "contact": "you@example.org",
  "description": "One line about the look, 140 characters at most",
  "file": "themes/your-name.theme",
  "sha256": ""
}
```

- `github` (your user name, no `@`) and `contact` (an email or an `https://` page) are optional and public once
  merged: leave out (or leave empty) the ones you don't want shown.
- `index.json` is a list: put a comma between your entry and the one before it.
- Leave `sha256` empty and leave out `added` (an empty `"added": ""` is fine too) and `old_sha256` (the checksums of a theme's
  earlier versions: by them iSekur offers the update to those who installed one). Both are filled in when your theme
  is merged.

<details open>
<summary><b>On the GitHub website</b> (nothing to install)</summary>
<br>

1. **Fork.** Sign in to GitHub, open [gcanosa/isekur-themes](https://github.com/gcanosa/isekur-themes), press
   **Fork**, then **Create fork**. You now have your own copy.
2. **Copy the template.** In your fork, open `docs/template.theme`, press **Raw**, and copy the text.
3. **Create your theme.** Back on your fork's main page, choose **Add file → Create new file**.
   - Name it `themes/your-name.theme` (typing the `/` makes the folder).
   - Paste the template and change the colors.
   - Press **Commit changes…**, choose **Create a new branch for this commit**, name it `add-your-name`, and
     press **Propose changes**. If GitHub shows an "Open a pull request" page now, leave it for step 5.
4. **Add your details.** Pick the `add-your-name` branch in the branch menu, open `index.json`, press the
   ✏️ pencil, add your entry, and commit to the same branch.
5. **Open the pull request.** Press **Contribute → Open pull request**. The base must be
   `gcanosa/isekur-themes`, branch `main`. Say what the theme is for, then **Create pull request**.

To try your theme in iSekur first, download your file from your fork into `~/.config/isekur/themes/` and run
`/theme your-name`.

</details>

<details>
<summary><b>From the command line</b> (git and python3)</summary>
<br>

1. **Fork and clone.** With the [GitHub CLI](https://cli.github.com/):

   ```sh
   gh repo fork gcanosa/isekur-themes --clone
   cd isekur-themes
   ```

   Or press **Fork** on GitHub, then:

   ```sh
   git clone https://github.com/<you>/isekur-themes.git
   cd isekur-themes
   ```

2. **Make a branch:**

   ```sh
   git checkout -b add-your-name
   ```

3. **Write the theme** and try it in iSekur:

   ```sh
   cp docs/template.theme themes/your-name.theme      # then edit it
   mkdir -p ~/.config/isekur/themes
   cp themes/your-name.theme ~/.config/isekur/themes/ # and /theme your-name in iSekur
   ```

4. **Add your entry** to `index.json`.
5. **Check.** It must end with no errors (the notes about the sha256 and the date are fine):

   ```sh
   python3 check.py
   ```

6. **Commit and push:**

   ```sh
   git add themes/your-name.theme index.json
   git commit -m "Add the your-name theme"
   git push -u origin add-your-name
   ```

7. **Open the pull request:**

   ```sh
   gh pr create --repo gcanosa/isekur-themes --fill
   ```

   Or open the link `git push` printed.

</details>

### After you open it

- **The check runs on your pull request.** If it fails, its log names the file and the line. Fix it on the same
  branch (edit and commit on the website, or commit and `git push`) and the pull request picks it up.
- **A maintainer reviews it:** that it reads well, that the name is free, and that the description is honest.
- **Once it's merged**, the sha256, the date, the table above and a screenshot of iSekur in your theme (the same chat
  as every other theme's) are made by themselves, and your theme shows under **Available** in everyone's `/theme`.
  Change the theme later and its screenshot is made again.

> [!IMPORTANT]
> By contributing, you agree your theme is released under GPL-3.0-or-later, like iSekur (see [LICENSE](LICENSE)).
> You keep the copyright to your own work.

## The format

A theme is a plain text file named `<name>.theme`, under 16 KB. Lines starting with `#` or `;` are comments. It has
three sections, and each line inside one is `key = value`:

```ini
[colors]
default = #d8e6f2 #0d1b2a
error   = #ef476f #0d1b2a bold

[nicks]
palette = #4cc9f0 #7ae7c7 #ffb703 #f4a261

[layout]
nicklist       = on
nicklist_width = 18
```

<details>
<summary><b><code>[colors]</code></b>: the elements iSekur draws</summary>
<br>

Each value is `<text> [background] [attributes]`:

- **Colors**: `#rrggbb` (exact on a truecolor terminal), a number `0`-`255` (xterm palette), a name
  (`black red green yellow blue magenta cyan white grey orange pink purple brightwhite`) or `default`
  (the terminal's own color).
- **Attributes**: `bold italic underline reverse dim`, in any position after the colors.
- **`default` is required.** It is the text and background everything else falls back to. Its text must
  read on its background at 4.5:1 contrast or more (the WCAG standard for normal text).
- Any other key you leave out takes the `default` colors.

[docs/template.theme](docs/template.theme) lists every key with what it colors.

</details>

<details>
<summary><b><code>[nicks]</code></b>: the nick colors</summary>
<br>

`palette` is up to 16 colors, separated by spaces. Each nick gets one by its name. With one color, nicks
are not colored. Leave the section out and iSekur uses a built-in palette.

</details>

<details>
<summary><b><code>[layout]</code></b>: sizes and symbols</summary>
<br>

| Key | Values |
|---|---|
| `nicklist`, `tabbar`, `topicbar` | `on` or `off`: whether the user list, the tab list and the topic bar show when you switch to the theme (Alt+L, Alt+U and Alt+T still toggle them) |
| `nicklist_width`, `tab_bar_width`, `nick_width` | whole numbers (columns) |
| `nicklist_groups` | `on` or `off`: a heading over each rank in the user list (Operators, Voiced, Users). Needs iSekur 0.6.3 |
| `timestamp` | a time format such as `%H:%M` |
| `separator`, `nick_brackets`, `event_marker` | text |
| `font` | a font stack for the webchat, ending in `monospace` or `sans-serif` for those without the first ones (say where to get it: see [Fonts](#fonts)) |
| `tab_bar_position` | `top`, `left` or `right`: the terminal's tabs as a bar or a tree down that side (a user's own `/set tab_bar_position` wins) |
| `window` | `mac` or `win95` (the webchat's dialog buttons) |
| `mirc_colors` | `on` or `off` (off shows mIRC color codes as plain text) |
| `frame_radius`, `frame_gap` | `0` to `24` (pixels): the webchat's chat as a window beside the tab list, with rounded corners and a gap of the tab list's color around it |
| `frame_shadow` | `on` or `off` (a shadow around that window) |
| `font_size` | `8` to `40` (pixels): the webchat's text size; a user's own `/set web_font_size` wins |
| `crt` | `on` or `off`: the webchat gets a soft glow around the text and faint scanlines, like a CRT |

</details>

<details>
<summary><b><code>[formats]</code></b>: your own wording of a few lines</summary>
<br>

| Key | iSekur's wording | Notes |
|---|---|---|
| `join` | `$nick ($host)$account has joined $chan` | starts with `$nick ` and keeps ` has joined ` |
| `topic` | `Topic: $text` (also `$chan`) | starts with `Topic: ` or `Topic (` |
| `topic_set` | `Topic set by $nick on $date` (also `$chan` and `$host`) | `$ctime` is `$date` as `Sat Nov  8 07:36:50 2014` |
| `created` | `Channel $chan created $date` | `$ctime` too |
| `status` | `[time] [nick(+modes)] [1:network/#chan(+modes)]` | the start of the status bar; activity, lag and the rest follow it. Needs iSekur 0.6.2 |
| `prompt` | `[#chan]` | before the input line, a space is added; `prompt =` shows none. Phones don't show a prompt. Needs iSekur 0.6.2 |
| `whois` | a card in the webchat, a frame in the terminal | your own rows, `\n` between them. Needs iSekur 0.6.3 |

`status` and `prompt` take `$time`, `$win` (tab number), `$nick`, `$umodes`, `$tab`, `$chan` (channels only), `$query`
(private chats only), `$users` (how many are in the channel), `$modes` and `$net`. `$umodes` and `$modes` carry their
`+`. A `{...}` group is left out when a word in it is empty: `{ on $chan{ ($modes)}}`. `\{` and `\}` show a brace.

[themes/bitchx.theme](themes/bitchx.theme) uses the first four, `status` and `whois`. A new wording shows on lines that arrive after you switch (a whois changes at once).

`whois` takes `$nick`, `$name`, `$address`, `$real` (the real host), `$server`, `$about` (the server's description), `$channels`, `$away`, `$modes`,
`$idle`, `$signon`, `$status` (`an IRC operator`, `using a secure connection`, `logged in as x`...) and `$info` (anything else the server says).
A row with an empty word is left out, and one with `$status` or `$info` comes once for each. Colors are irssi's and BitchX's codes: `%K` `%G` `%c`...,
`%_` bold, `%n` back to normal; `%|` marks where a long row goes on. With `nick_width = 0`, write your client's marker (`-!-`, `***`) yourself.

</details>

<details>
<summary><b>Valid and not valid</b>: examples</summary>
<br>

| ✅ Valid | ❌ Not valid (and why) |
|---|---|
| `error = #ef476f` | `error = #ef4` (must be six hex digits) |
| `error = red bold` | `error = red green blue` (at most two colors: text and background) |
| `error = default` | `error = ochre` (not a name iSekur knows; it would silently use the terminal's color) |
| `default = #d8e6f2 #0d1b2a` (readable) | `default = #333333 #444444` (too low contrast to read) |
| `[colors]` with `default` set | `[colors]` with no `default` line |
| `nicklist_width = 18` | `nicklist_width = wide` |
| `window = win95` | `window = osx` |
| `frame_radius = 5` | `frame_radius = 40` (24 at most) |
| `[colors] link = #7aa2f7 default` | `[cheese]` (unknown section) and `cheese = red` (not a key iSekur reads) |
| A file under 16 KB, named `example-ocean.theme` | A name iSekur ships (`dracula.theme`), or capitals and spaces |

</details>

> [!WARNING]
> Never put code, links or anything else in a theme. It is only colors and layout, and that is all it can do.

## Questions

Open an [issue here](https://github.com/gcanosa/isekur-themes/issues) for a theme or the format, or in the
[iSekur repo](https://github.com/gcanosa/iSekur/issues) for anything about the client itself.
