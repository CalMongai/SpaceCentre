# Cranfield Space Centre — site

The menu, footer and page framing now live in **one place each**. You edit a
single file and rebuild; every page picks the change up.

## Running the build

From this folder:

```
python3 build.py
```

That reads `partials/` and `pages/`, and writes the ten `.html` files into this
folder. Those `.html` files plus `assets/` are the website — upload them exactly
as before. Nothing about hosting changes, and the pages still work when opened
straight off disk.

`partials/` and `pages/` are source. They don't need to go on the server, though
it does no harm if they do.

## What lives where

| To change | Edit |
|---|---|
| The menu | `partials/header.html` |
| The footer | `partials/footer.html` |
| Fonts, stylesheet links, anything in `<head>` | `partials/head.html` |
| The mobile menu behaviour | `partials/scripts.html` |
| All styling, colours, spacing | `assets/styles.css` |
| The content of one page | `pages/<name>.html` |
| Images, video, logos | `assets/` |

## Adding a section

1. Create `pages/outreach.html`, starting with this block:

   ```
   ---
   title: Outreach
   description: One sentence, used by Google and by link previews.
   ---
   ```

   then the page content below it. Copy an existing page to get the shape.

2. Add one line to the menu in `partials/header.html`:

   ```html
   <a href="outreach.html">Outreach</a>
   ```

3. Run `python3 build.py`.

The "you are here" highlight is applied automatically — a menu link pointing at
the page being built gets `class="active"`. You never set it by hand.

## Page-specific JavaScript

Three pages have their own script (the Study sub-menu, the Publications tabs,
the Contact email). In those files the script sits below a marker line:

```html
<!-- @scripts -->
<script> ... </script>
```

Anything below that marker is placed after the shared script. If a page has no
marker, it just doesn't get one.

## If the build complains

It stops with a plain message rather than writing a broken site — a missing
`title:` or `description:`, or a missing partial. Fix what it names and run it
again. It only ever writes the ten `.html` files, so a failed run leaves the
previous ones untouched.

## Note

This build was verified to produce **byte-for-byte identical** output to the
previous hand-maintained site, so moving to it changed nothing on the page.

## The favicon

`assets/favicon.svg` and friends are the browser-tab icon: the **C from the wordmark**,
lifted out of `assets/logo.svg` as an outline (so it is the same letterform, and depends
on no font), with an eight-spoke star in the bowl.

| File | Used for |
|---|---|
| `assets/favicon.ico` | 16/32/48px — older browsers, bookmark bars |
| `assets/favicon.svg` | modern browsers, any size |
| `assets/favicon-bare.svg` | alternative: dark C on transparent, no red tile |
| `assets/apple-touch-icon.png` | iOS home screen (180px) |
| `assets/icon-192.png`, `icon-512.png` | Android home screen |

All four `<link>` lines live in `partials/head.html`, so they are set once for the
whole site.

To use the bare version instead of the red tile, change one line in `partials/head.html`:

```html
<link rel="icon" href="assets/favicon-bare.svg" type="image/svg+xml">
```

and rebuild. (`favicon-bare.svg` flips the C to white on dark browser chrome via
`prefers-color-scheme`; the `.ico` cannot do that, which is why the tile is the default.)
