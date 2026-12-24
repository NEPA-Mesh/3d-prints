# Add a design

You must have a GitHub account. An account is free of charge.

## The easy method: the form

1. Open the [submission form](../../../issues/new?template=submit-design.yml).
2. Complete the form and attach your files.
3. Send the form.

A maintainer does the remaining steps for you.

## The full method: a pull request

With this method, the history shows you as the person who added the design.

### Prepare the folder on your computer

1. Open the [first page of the repository](../../../).
2. Select **Code**, then **Download ZIP**. Open the ZIP file.
3. Find the `_template` folder and make a copy of it.
4. Give the copy the name of your design. Use lowercase letters and dashes, for example `solar-case`.
5. Put your files in the correct folders:
   - `3mf`, `stl` or `obj`: files that are ready to print. One format is sufficient.
   - `model`: files that you can edit.
   - `images`: a photo of the printed part. Use the name `photo.jpg`. Refer to [Hidden data in photos](#hidden-data-in-photos).
6. Open `design.yaml` in a text editor. Replace the example data with your data. Delete the optional lines that you do not use.
7. Open `README.md` in a text editor. Tell what the design is and how you printed it.

The [examples](../examples/) show how a completed folder looks.

### Hidden data in photos

A phone writes hidden data in a photo: the location, the date and the phone model. The program removes this data from the photos in your pull request. But GitHub keeps the original photo in the history of the pull request, and all persons can see it there. Thus remove the location before you send a photo. One method: turn off the location for the camera, then take the photo.

If you have Python, you can use the same program on your computer: `python3 scripts/clean_images.py`.

### Put the folder in its location

For a design that fits all devices, go to the next section.

For a design that fits one device, the folder must be in a model folder, and the model folder must be in a maker folder. Make these folders on your computer. For example, make `heltec`, put `v3` in it, and put `solar-case` in `v3`.

### Send the design

1. On GitHub, open the folder for your type of design: [`devices`](../devices/), [`mounting`](../mounting/) or [`antennas`](../antennas/).
2. Select **Add file**, then **Upload files**. If GitHub tells you to make a fork, make the fork. A fork is your own copy.
3. Move your folder from your computer into the browser window. For a device, move the maker folder. If not, move the design folder.
4. Make sure that the list shows the full path of each file, for example `heltec/v3/solar-case/design.yaml`.
5. In the first text box, write what you add. Example: `feat(heltec): add solar case for v3`. Use the same form: `feat`, the maker or the folder in parentheses, a colon, and what you add.
6. Select **Propose changes**.
7. Select **Create pull request**. Make sure that the title has the form of step 5. Complete the checklist. Select **Create pull request** again.

### After you send it

- The program removes hidden data from your photos. If it finds some, it adds a commit to your pull request.
- The program adds a file with the name `datapackage.json` to your design. This is correct. Do not change it.
- A green check mark tells you that the program found no problems.
- A red cross tells you that you must correct something. Refer to [Correct a failed check](correct-a-failed-check.md).
- A maintainer makes sure that the files have the correct format and structure, and possibly asks a question. The maintainer does not examine the design itself. Answer in the pull request.
- When the maintainer merges the pull request, your design is in the repository.
