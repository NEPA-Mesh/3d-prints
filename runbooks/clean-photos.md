# Remove hidden data from photos

A phone writes hidden data in a photo: the location, the date and the phone model. Remove this data before you send a photo. GitHub keeps the first version of each photo that you send.

You must have [Python](https://www.python.org/downloads/). You do not have to install anything else.

The program replaces the photo. Use a copy of the photo if you want to keep the date and the location in your own album.

## Clean your photos

1. Download the repository: on its [first page](../../../), select **Code**, then **Download ZIP**. Open the ZIP file.
2. Open a terminal. On a Mac, open **Terminal**. On Windows, open **Command Prompt**.
3. On a Mac, type `python3` and a space. On Windows, type `py` and a space.
4. Move the file `clean_images.py` from the `scripts` folder into the terminal window.
5. Type a space. Then move your photos, or a folder with photos, into the terminal window.
6. Press Enter.

The program shows the name of each photo that it cleaned. When it shows `The images have no hidden data`, you can send the photos.

If a line starts with `-`, the program did not clean that file. Refer to [Correct a failed check](correct-a-failed-check.md).

## If you use Git

Run this command from the top of the repository before you commit. It cleans all images in the repository.

```bash
python3 scripts/clean_images.py
```
