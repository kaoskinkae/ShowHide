# ShowHide

**JLRoman** created ShowHide for macOS. The original credits name JLRoman for engineering, interface design, testing and documentation. [Historical listing and usage notes](https://mac.majorgeeks.com/files/details/showhide.html).

[Release 1.0](https://github.com/kaoskinkae/ShowHide/releases/tag/v1.0) · [Download ZIP](https://github.com/kaoskinkae/ShowHide/releases/download/v1.0/ShowHide-1.0.zip) · [Guía en castellano](GUIA.md) · [Review the generator](traducir.py)

## What ShowHide does

The original Intel utility can show hidden items in Finder. Dropping individual files onto its Dock icon can change their hidden flags. These actions have different effects. If you only want to inspect hidden files, avoid dropping files onto the app.

**Opening the application may relaunch Finder.** Finish any ongoing file operations first. Hiding an item does not restrict access to it.

## Spanish edition

This independent translation covers 15 menu and window titles and five credit headings. JLRoman’s credits and original illustrations remain intact. The generator creates a separate Spanish-only copy using your own installation. The public ZIP contains the generator and documentation. It does not include JLRoman’s executable or artwork.

On macOS with Python 3.8 or later, extract the ZIP and run `python3 traducir.py` from the extracted directory. The script defaults to `/Applications/ShowHide.app` and also accepts an app path as its argument. It checks the hashes of the executable and interface before creating **ShowHide ES.app** next to the script. Existing copies are never overwritten.

## Verification and limits

The tested original identifies itself as ShowHide 1.0, build 1, for Intel x86_64. The generator checks the interface structure after translation. The executable matched the original byte for byte. macOS Foundation selected the Spanish MainMenu resource. On 14 December 2026, kaoskinkae confirmed that the Spanish edition worked on their Mac. Drag-and-drop behavior was not verified separately. No official GitHub repository was verified.

<sub>Spanish localization · kaoskinkae · Prepared with OpenAI Codex</sub>
