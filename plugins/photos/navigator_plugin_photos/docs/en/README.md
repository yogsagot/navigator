# Photos

The photos plugin shows what a picture's EXIF says in the panels, renames pictures by when they were taken, and
transforms many pictures at once. It needs Pillow, the Python imaging library (`pip install Pillow`); without it the
commands are greyed and say so.

## In the panels

The *Columns Setup* box (`Alt+K`) has three columns for the detailed view, off at first:

| Column | What it shows |
|---|---|
| *Taken* | When the picture was taken, as the camera recorded it |
| *Camera* | The camera's make and model |
| *Pixels* | Its width and height, the way it is seen (a picture the camera recorded as turned is shown turned) |

`Alt+B` (sort order) has *by date taken*: pictures from the oldest, then the files that do not say when they were
taken.

The pictures are only read while one of these columns is shown, or the panel is sorted by date taken, so the plugin
costs nothing in a directory where you do not use them. JPEG, TIFF, PNG, WebP and (with Pillow's plugins for them)
HEIC and AVIF pictures are read.

## Renaming by date taken

Select the pictures and choose `Utilities > Plugins > Photos (EXIF) > Rename by date taken...`, or the same entry in a
picture's right-click menu (under *Plugins*). It opens the multi-rename box (`Alt+A`) with each picture's date taken as its time and
the name mask `[Y]-[M]-[D]_[h][m][s]`, so `IMG_4021.jpg` becomes `2026-07-14_183302.jpg`. Everything the box does is
there: change the mask (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), see every new name before anything is renamed, and undo
the renaming with `Ctrl+Z`. A picture that does not say when it was taken uses its file's time.

The mask you began with here is not kept as the box's own: the next `Alt+A` starts from what you last used there.

## Transforming pictures

Select the pictures and choose `Utilities > Plugins > Photos (EXIF) > Transform pictures...`:

| Choice | What it does |
|---|---|
| *Turn upright* | Turns each picture the way the camera recorded it was held, so it shows the right way up everywhere |
| *Make smaller* | Shrinks a picture whose longest side is more than the number of pixels given; a smaller one is left as it is |
| *Strip metadata* | Leaves out the EXIF (camera, settings, the place it was taken) and the colour profile. Do this before sharing pictures |
| *Keep file times* | The new files keep the originals' modification times |
| *File format* | Saves as JPEG, PNG, WebP or TIFF, or each in its own format |
| *Quality* | For JPEG and WebP: 95 is hardly told from the original, lower is smaller |
| *Write* | Over the originals, or as new files whose names have the suffix added (`photo_edited.jpg`) |

Saving a JPEG again loses a little quality each time, whatever is chosen. Converting to another format writes a new
file (`photo.png`) and leaves the original. Each picture is written whole or not at all: one that fails is listed at
the end, and the others are done.
