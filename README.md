# strapodrums — GitHub Pages edition

This folder is the complete strapodrums website. It includes MEDEA in Cyprus; Dying of Thirst in Canada; and St. Mincer, Straposféra and Choré Vzťahy in Czechia, with the original releases and performances plus MEDEA's “Sergio.” Videos are available within each band's expandable collection, with a featured performance accessible through “Watch me play” in the hero.

## Publish free on GitHub Pages

Extract this ZIP, then create a public GitHub repository and upload the extracted contents to its root. Keep `index.html`, `styles.css`, `app.js`, `favicon.svg`, `.nojekyll` and the complete `assets/` directory together. Upload the files and directories inside the extracted folder, rather than nesting that folder inside the repository. Commit the uploaded files to the `main` branch.

Open the repository's **Settings → Pages**. Under the publishing source, choose **Deploy from a branch**, select **main** and **/(root)**, and select **Save**. GitHub will show the published site address when deployment is ready. Open that HTTPS address to use the embedded video players. A public repository is the straightforward GitHub Free hosting option. The current procedure is documented in [GitHub's official publishing-source instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

The site uses relative asset paths, so it works at a GitHub project address or a domain root. No Node.js packages, database, paid Linktree plan or separate build service is needed to serve these files.

## Preview on your computer

Open a terminal in this extracted folder and run:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Visit `http://127.0.0.1:8000/` in your browser. Stop the server with Ctrl+C when finished. Python is optional for publishing; this command is just a convenient local HTTP preview.

On HTTP or HTTPS pages, clicking a video opens the YouTube player in a dialog. Closing the dialog stops it. If you open `index.html` directly as a `file://` page, the video links open their original YouTube pages instead, because direct file previews do not supply a normal website origin.

The dialog also includes a direct “Watch on YouTube” link. YouTube controls whether each recording can be embedded, and playback depends on the visitor's connection, browser settings and YouTube's requirements. Playback of every recording in every environment is not guaranteed. Bandcamp and Spotify links open the original listening pages.

## Edit the content

The live page is `index.html`, the design is `styles.css`, and the mobile menu and video player dialog are in `app.js`. You can edit these directly. `content.json` and `build.py` are included as optional editable source; they are not required for visitors to use the site.

To change the band collection, locations or releases, edit `content.json`. Page structure, hero copy and the featured MEDEA section are in the `build.py` template. Then, from this folder, regenerate the page with:

```sh
python3 build.py --output .
```

Use `--output .` in this exported package so that the regenerated `index.html` stays at the website root. The generator overwrites `index.html`, `favicon.svg` and `.nojekyll`; direct edits to generated files should also be reflected in the template if you plan to regenerate later. CSS, JavaScript and assets stay in place. Commit changed files to `main` to update GitHub Pages.

## Design and accessibility

The responsive layout supports narrow phones and wider screens. It includes semantic sections and headings, a skip link, visible keyboard focus, native expandable band collections, keyboard-operable player and menu controls, descriptive image alternatives, and reduced-motion preferences. Releases remain normal links, and band collections work without JavaScript.

Images are local WebP files. Fonts are hosted locally, with license and attribution notices in `assets/fonts/`. Video players are created only when a visitor chooses a recording. The website has no Linktree-hosted image or font dependency.

## Location labels

Country labels describe where each band is based. Individual performance titles retain the venue and country, so St. Mincer's Czechia label and its recording at Collosseum in Slovakia remain distinct.
